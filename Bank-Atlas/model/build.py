"""Build a small text snapshot from this example's schema and records. No network calls."""
import json
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, OWL, SKOS
from rdflib.exceptions import UniquenessError

ROOT = Path(__file__).resolve().parent
B = Namespace('https://example.org/atlas/')


def case_guides():
    """Project questions and ownership only. Withhold all the scripted results."""
    cases = json.loads((ROOT / 'customer-cases.json').read_text(encoding='utf-8'))
    rows = ['', 'FICTIONAL CASE GUIDES | Checklists only. No findings or real procedures.']
    seen = set()
    for case in cases:
        if case['owner'] != case['teams'][0][0]:
            raise ValueError('First team must coordinate this example')
        rows.extend(['', f"{case['id']} | {case['title']}", case['voice'],
                     'Follow-up coordinator: ' + case['owner'], case['connection']])
        for team, check, key, _ in case['teams']:
            if key in seen:
                raise ValueError('Duplicate case evidence ID')
            seen.add(key)
            rows.append(f'[{key}] {team} | {check}')
        rows.append('Closure check: ' + case['verify'])
    return rows


def generate(schema, facts, version='v1'):
    def single(graph, subject, predicate):
        try:
            value = graph.value(subject, predicate, any=False)
        except UniquenessError as exc:
            raise ValueError(f'Conflicting values for {subject} {predicate}') from exc
        if value is None:
            raise ValueError(f'Missing {predicate} on {subject}')
        return value

    def label(x):
        return str(single(facts, x, RDFS.label))

    def describe(x):
        if not str(x).startswith(str(B)):
            raise ValueError(f'Unexpected identifier {x}')
        return f'{label(x)} [{str(x)[len(str(B)):]}]'

    def aliases(x):
        return ', '.join(sorted(str(a) for a in facts.objects(x, SKOS.altLabel)))

    # This demo profile is deliberately narrower than OWL. Enforce endpoint types
    # explicitly. Domain and range declarations alone are not input validation.
    def fits(entity, required):
        actual = single(facts, entity, RDF.type)
        return required in schema.transitive_objects(actual, RDFS.subClassOf)

    for a, prop, z in facts:
        if prop in (RDFS.label, SKOS.altLabel):
            continue
        if prop == RDF.type:
            if (z, RDF.type, OWL.Class) not in schema:
                raise ValueError(f'Unknown class {z}')
            label(a)
            continue
        if (prop, RDF.type, OWL.ObjectProperty) not in schema:
            raise ValueError(f'Unmapped relation {prop}')
        if not fits(a, single(schema, prop, RDFS.domain)) or not fits(z, single(schema, prop, RDFS.range)):
            raise ValueError(f'Invalid endpoints {a} {prop} {z}')

    services = sorted(facts.subjects(RDF.type, B.Service))
    journeys = sorted(x for x in facts.subjects(RDF.type) if fits(x, B.Journey))
    if not services or not journeys:
        raise ValueError('Empty demo graph')
    rows = [f'BANK ATLAS | FICTIONAL SNAPSHOT {version} | Training only',
            'Source IDs are the local identifiers in ' + ('facts-v2.ttl' if version == 'v2' else 'facts.ttl') + '. The snapshot is partial.',
            'Taxonomy and predicates come from schema.ttl. A link is a dependency, not proof of an outage.',
            'A proposed link is not a current dependency. An absent link means unknown.']
    if version == 'v2':
        rows.append('Fictional review R04 verified P04 uses S01. Card Servicing and Identity Platform checked the replacement flow in exercise E04.')
    for service in services:
        team = single(facts, service, B.serviceOwner)
        rows += ['', 'SERVICE ' + describe(service), 'Aliases: ' + aliases(service),
                 'Current service owner: ' + describe(team)]
        for old in sorted(facts.objects(service, B.previousOwner)):
            if old == team:
                raise ValueError('Conflicting historical and current owner')
            rows.append('Former service owner only: ' + describe(old))
        for rel, status in ((B.uses, 'DOCUMENTED'), (B.candidateService, 'PROPOSED ONLY')):
            for j in journeys:
                owner = single(facts, j, B.journeyOwner)
                if not list(facts.objects(j, B.requires)):
                    raise ValueError('No process for ' + describe(j))
                for process in sorted(facts.objects(j, B.requires)):
                    if (process, rel, service) not in facts:
                        continue
                    if (process, B.uses, service) in facts and (process, B.candidateService, service) in facts:
                        raise ValueError('Conflicting dependency states')
                    category = single(schema, single(facts, j, RDF.type), RDFS.label)
                    action = 'uses' if rel == B.uses else 'has an unverified proposed link to'
                    rows += ['', f'{status} | {category} | {describe(j)}',
                             f'{describe(j)} requires {describe(process)} which {action} {describe(service)}.',
                             'Journey owner: ' + describe(owner)]
                    if aliases(j):
                        rows.append('Journey alias: ' + aliases(j))
    rows.extend(case_guides())
    return '\n'.join(rows) + '\n'


def reviewed_copy(facts):
    # Simulate precisely one authorized fictional change. This is a fixture,
    # not an approval mechanism. Never run it on actual business records.
    proposed = (B.P04, B.candidateService, B.S01)
    confirmed = (B.P04, B.uses, B.S01)
    if proposed not in facts or confirmed in facts:
        raise ValueError('Expected only the proposed P04 to S01 connection')
    result = Graph()
    for ns, iri in facts.namespaces():
        result.bind(ns, iri)
    result += facts
    result.remove(proposed)
    result.add(confirmed)
    return result


if __name__ == '__main__':
    schema = Graph().parse(ROOT / 'schema.ttl', format='turtle')
    facts = Graph().parse(ROOT / 'facts.ttl', format='turtle')
    snapshot = generate(schema, facts)
    reviewed = reviewed_copy(facts)
    second = generate(schema, reviewed, 'v2')
    (ROOT / 'facts-v2.ttl').write_text(reviewed.serialize(format='turtle').rstrip() + '\n', encoding='utf-8')
    (ROOT.parent / 'Bank-Atlas-Knowledge-v2.txt').write_text(second, encoding='utf-8')
    schema.serialize(destination=ROOT / 'schema.owl', format='xml')
    (ROOT.parent / 'Bank-Atlas-Knowledge.txt').write_text(snapshot, encoding='utf-8')

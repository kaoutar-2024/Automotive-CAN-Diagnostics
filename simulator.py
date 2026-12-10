import json


def generate():
    return [{'sample': i, 'value': v} for i, v in enumerate([20, 22, 21, 80, 23]) if i != 2]


def analyze(records):
    findings = []
    previous = -1
    for record in records:
        index = record['sample']
        if index > previous + 1:
            findings.append({'type': 'missing_sample', 'count': index - previous - 1})
        if not 0 <= record['value'] <= 50:
            findings.append({'type': 'range_violation', 'sample': index})
        previous = index
    return findings


if __name__ == '__main__':
    print(json.dumps(analyze(generate()), indent=2))

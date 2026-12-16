"""Check a complete ordered quiz in memory; never persist student input."""
import json
import re
import sys
import unicodedata

BOOL = dict.fromkeys(('对','正确','是','√','✓','T','TRUE'), '对')
BOOL.update(dict.fromkeys(('错','错误','否','×','✗','F','FALSE'), '错'))

def normalize(token, allowed):
    token = token.upper()
    if allowed == '判断':
        return BOOL.get(token)
    if not token or len(set(token)) != len(token) or not set(token) <= set(allowed):
        return None
    return ''.join(sorted(token))

def parse_reply(reply):
    text = unicodedata.normalize('NFKC',reply).strip(' \t\r\n,，、;；。')
    # Parse labels before splitting answers: 、 can serve either role.
    if re.match(r'[0-9]',text):
        parts = re.split(r'(?:^|[\s,、;。]+)([0-9]+)\s*[.、:)。]\s*',text)
        if parts[0] or parts[1::2] != [str(i) for i in range(1,len(parts)//2+1)]:
            return []
        return [x.strip() for x in parts[2::2]]
    return re.split(r'[\s,、;。]+',text)


def grade(key, allowed, reply, types=None):
    if not key or len(allowed) != len(key) or (types is not None and len(types)!=len(key)):
        raise ValueError('请核对题数')
    tokens = parse_reply(reply)
    if len(tokens) != len(key):
        return {'status':'review'}
    unclear, wrong = [], []
    for n,(k,a,t) in enumerate(zip(key, allowed, tokens),1):
        expected = normalize(k,a)
        if expected is None:
            raise ValueError('请核对答案表')
        kind = types[n-1] if types is not None else (
            '判断' if a=='判断' else '单选' if len(expected)==1 else '多选')
        if kind not in ('判断','单选','多选') or (kind=='判断')!=(a=='判断') or (kind=='单选' and len(expected)!=1):
            raise ValueError('请核对题型和答案表')
        actual = normalize(t,a)
        if kind=='单选' and len(t)!=1:
            actual = None
        if actual is None:
            unclear.append(n)
        elif expected != actual:
            wrong.append(n)
    if unclear:
        return {'status':'review','items':unclear}
    return {'score':len(key)-len(wrong),'total':len(key),'wrong':wrong}

if __name__ == '__main__':
    print(json.dumps(grade(**json.load(sys.stdin))))

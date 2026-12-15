"""Offline structural audit of weekly CSVs. Does not verify web content or prove popularity."""
import argparse
import csv
import datetime as dt
from pathlib import Path
from urllib.parse import urlsplit


def site(url):
    try:
        u = urlsplit(url)
        host = (u.hostname or '').lower().removeprefix('www.').rstrip('.')
        if u.scheme not in ('https', 'http') or '.' not in host or not u.path.strip('/') or u.username or any(c.isspace() for c in url):
            return ''
        return host
    except ValueError:
        return ''


def check(notes, as_of):
    data = {}
    problems = []
    for item in (notes or '').split(';'):
        key, sep, val = item.strip().partition('=')
        if sep:
            if key in data:
                problems.append('duplicate ' + key)
            data[key] = val.strip()
    for key in ('source_1_claim','source_2_claim','taiwan_localization','screen_test','visual_proof'):
        if data.get(key,'').lower() in ('','...','待補','證據不足','n/a','tbd','國際秋冬系列與近期時尚編輯整理'):
            problems.append(key)
    hosts = []
    for i in (1,2):
        key = f'source_{i}_'
        host = site(data.get(key+'url',''))
        if not host:
            problems.append(key+'url')
        hosts.append(host)
        date = data.get(key+'date','')
        try:
            published = dt.date.fromisoformat(date)
            if published > as_of or published.isoformat()!= date:
                raise ValueError
        except ValueError:
            problems.append(key+'date')
    if all(hosts) and (hosts[0]==hosts[1] or hosts[0].endswith('.'+hosts[1]) or hosts[1].endswith('.'+hosts[0])):
        problems.append('same host')
    if data.get('local_url') and not site(data['local_url']):
        problems.append('local_url')
    return problems


def audit(path, as_of):
    with path.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if not rows:
        print('No rows')
        return 1
    seen=set()
    count=0
    for r in rows:
        key=(r.get('id') or '').strip()
        errors=check(r.get('notes'),as_of)
        if not key or key in seen or None in r:
            errors.append('id or CSV shape')
        seen.add(key)
        if errors:
            count+=1
            print(key or '?', ', '.join(errors))
    print(f'{len(rows)} rows, {count} need evidence or correction. Review sources and recency manually.')
    return int(bool(count))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('csv',type=Path)
    cli.add_argument('--as-of',type=dt.date.fromisoformat,default=dt.date.today())
    args=cli.parse_args()
    raise SystemExit(audit(args.csv,args.as_of))

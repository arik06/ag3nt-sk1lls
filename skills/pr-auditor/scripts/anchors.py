import ast
import json
import re
import sys


def path_from_header(raw):
    path = raw.rstrip(b'\r\n').split(b'\t', 1)[0]
    if path == b'/dev/null':
        return None
    if path.startswith(b'"'):
        path = ast.literal_eval('b' + path.decode('ascii'))
    return path.decode('utf-8', 'surrogateescape').split('/', 1)[1]


def anchors(lines):
    active = False
    before = after = None
    for line in lines:
        if line.startswith(b'diff --git '):
            active = False
            before = after = None
        elif not active and line.startswith(b'--- '):
            before = path_from_header(line[4:])
        elif not active and line.startswith(b'+++ '):
            after = path_from_header(line[4:])
        elif match := re.match(rb'^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@', line):
            old, new = map(int, match.groups())
            active = True
        elif active and line.startswith(b'-'):
            yield before, old, 'LEFT'
            old += 1
        elif active and line.startswith(b'+'):
            yield after, new, 'RIGHT'
            new += 1
        elif active and line.startswith(b' '):
            old += 1
            new += 1


if __name__ == '__main__':
    for path, number, side in anchors(sys.stdin.buffer):
        if path and number:
            print(json.dumps(dict(path=path, line=number, side=side)))

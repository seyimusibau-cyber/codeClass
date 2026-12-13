"""Quick check of one or more courses without a full build:  python3 tools/check_lessons.py html css [-v to print outputs]"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build
show = '-v' in sys.argv
bad = 0
for t in [a for a in sys.argv[1:] if a != '-v']:
    n = 0
    for f in sorted(glob.glob(f'content/{t}/*.md')):
        try:
            m = build.parse(f)
            ctx = {'n': 0, 'outputs': []}
            h = build.render_body(m['body_md'], ctx)
            assert '@@BLOCK' not in h and '```' not in h, 'a code fence was not understood'
            assert len(m['quiz']) >= 3, 'needs 3 quiz questions'
            for q in m['quiz']:
                assert 0 <= q['answer'] < len(q['options']) and q['why'] and q['q'], q
            build.quiz_html(m['quiz'])
            n += ctx['n']
            if show:
                print(f'##### {f}')
                for o in ctx['outputs']:
                    print(o + '\n--')
        except (Exception, SystemExit) as e:
            bad += 1
            print('PROBLEM', f, str(e)[-1800:])
    print(t, 'ok', n, 'blocks')
sys.exit(bool(bad))

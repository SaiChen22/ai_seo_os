"""Read only site membership and cache presence for fixed host groups on seo3."""
import datetime
import hashlib
import json
import pathlib


def main():
    root = pathlib.Path('/www/wwwroot/generic-directory')
    if not (root/'inc.php').is_file() or not (root/'sites').is_dir():
        raise SystemExit('Project path unverified')
    hosts = ('987lx.net gcav0.com 17video.cc cn-jinpaiyingyuan.com.cn dsfjlw.com '
             'hanmanacg.com.cn lan-s.com www.hmttvideo.com.cn www.luolitv.com.cn '
             'zgqcbj.com 0417jin.com www.dyl6.com www.987lx.net manhuadao-comic.com.cn '
             'www.zhujuedianshiju.com.cn www.jdztn.com www.manhuadao-comic.com.cn '
             'www.hanmanacg.com.cn').split()
    sites = sorted(p.parent.name for p in (root/'sites').glob('*/seo.txt'))
    overrides = [s.split('=')[0].strip() for s in (root/'sites/domains.txt').read_text(encoding='utf-8').splitlines()
                 if s.strip() and not s.strip().startswith('#')]
    def cache_counts():
        """Count metadata only. No hostnames outside the study are exported."""
        import os
        with os.scandir(str(root/'temp')) as entries:
            seen = set()
            for i,entry in enumerate(entries):
                if i >= 20000:
                    return {'state':'unknown, directory over sampling limit'}
                if entry.is_dir(follow_symlinks=False) and (root/'temp'/entry.name/'words.tmp').is_file():
                    seen.add(entry.name)
        folded = {h[4:] if h.startswith('www.') else h for h in seen}
        return dict(exact=len(seen), folded=len(folded),
                    configured_folded=len(folded.intersection(sites+overrides)))

    print(json.dumps(dict(source='seo3 site directory and cache metadata', root=str(root),
        at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        confidence='Current files only. Presence does not identify visitors, ownership or a historical response.',
        explicit=sites, overrides=overrides, cache_counts=cache_counts(),
        code_sha256={f:hashlib.sha256((root/f).read_bytes()).hexdigest()
                     for f in ['inc.php','public/index.php','templates/head.php'] if (root/f).is_file()},
        cache={h:(root/'temp'/h/'words.tmp').is_file() for h in hosts}),indent=2))


if __name__ == "__main__":
    main()

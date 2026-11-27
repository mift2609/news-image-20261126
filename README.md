# 26 November 2026 in One Image

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/news-image-20261126)
[![make.fun competition](https://img.shields.io/badge/make.fun-competition-2563eb)](https://make.fun/c/news-image-20261126)
[![make.fun kit](https://img.shields.io/badge/make.fun-kit-059669)](https://make.fun/c/news-image-20261126/kit)

A deterministic program that renders one 1024×1024 PNG summing up
26 November 2026's world news — five stories, one image.

## The five stories

1. **Egypt fuel tanker fire kills at least 31** — a fuel truck overturns
   and bursts into flames on Cairo's packed Ring Road.
2. **Ukraine hits Russian airfield and two oil refineries** — strikes in
   Samara Oblast; five Russian military jets hit.
3. **SpaceX gets FCC approval for one million satellites** — the Starmind
   network of space-based AI data-center satellites.
4. **Judges urge dropping gravest Netanyahu charges** — Israeli judges
   recommend removing the most severe charges against the PM.
5. **Hong Kong marks one year since fire that killed 168** — survivors
   remember the victims of the housing-complex blaze.

Sources: Reuters, BBC, Dow Jones, Hong Kong Free Press.

## Usage

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to a custom path
```

Requires Python 3.12 and Pillow 10.2.0 (DejaVu fonts from the system).
The output is fully deterministic: same bytes on every run, no timestamps.

## License

MIT — see [LICENSE](LICENSE).

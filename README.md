# anhnd3.github.io

Root GitHub Pages site for **Aiden (Nguyễn Duy Anh)**: https://anhnd3.github.io/

It serves the host-root files that a project site cannot provide:

- `/` — About page (canonical author profile; JSON-LD `Person` at `https://anhnd3.github.io/#person`)
- `/robots.txt` — host-wide crawler policy, listing every sitemap on this host
- `/sitemap.xml`, `/llms.txt`, Google Search Console verification and IndexNow key

Research articles currently live in the project site
[`research-portfolio`](https://github.com/anhnd3/research-portfolio) at
https://anhnd3.github.io/research-portfolio/ and are planned to move here.

## Deploy

Static files at the repository root are published by `.github/workflows/deploy.yml` on every push to `main`
(Settings → Pages → Source: GitHub Actions; a branch deploy of `main` / root serves the same files thanks to `.nojekyll`). `scripts/verify.py` checks canonical, JSON-LD,
robots and sitemap before upload; `scripts/indexnow.py` pings IndexNow after deploy.

## License

- Content: [CC BY 4.0](LICENSE-CONTENT.md)
- Code: [MIT](LICENSE)

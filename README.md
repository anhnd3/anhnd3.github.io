# anhnd3.github.io

Source for **Aiden (Nguyễn Duy Anh)**'s site: https://anhnd3.github.io/

| Path | Content |
| --- | --- |
| `/` | About page and canonical author profile (JSON-LD `Person` at `https://anhnd3.github.io/#person`) |
| `/research/` | Research home: index of all published studies, grouped by research year |
| `/articles/<slug>/` | Long-form research articles (self-contained HTML publications) |
| `/articles.html`, `/policy.html` | Archive and publication policy (Quarto pages) |
| `/robots.txt`, `/sitemap.xml`, `/feed.xml`, `/llms.txt` | Host-wide crawler policy, sitemap, Atom feed and AI-discovery file |

The site moved here from the project site `research-portfolio`
(`https://anhnd3.github.io/research-portfolio/`). Every old URL there is now a redirect page
(canonical + meta refresh) pointing to its new address.

## Build

The site is a [Quarto](https://quarto.org/) project. Articles and the About/Research home pages are
static HTML resources copied into `_site`; `articles.qmd` and `policy.qmd` are rendered by Quarto.

```bash
python scripts/generate_social_image.py   # social preview cards in assets/
quarto render
python scripts/verify_sitemap.py          # SEO checks; injects static pages into _site/sitemap.xml
python scripts/build_discovery.py         # _site/feed.xml
```

`.github/workflows/publish.yml` runs the same steps. Pull requests only build and validate; pushes to
`main` deploy to GitHub Pages and ping IndexNow. In **Settings → Pages → Build and deployment**, the
source must be **GitHub Actions**.

## Search engines

- Google Search Console: URL-prefix property `https://anhnd3.github.io/` (verified by HTML file and meta tag)
- Bing Webmaster Tools: `https://anhnd3.github.io/` (verified by meta tag)
- IndexNow key file at the repository root

Indexing and AI-search citations are not guaranteed; sitemap and schema only make the content discoverable.

## License

- Content: [CC BY 4.0](LICENSE-CONTENT.md)
- Code: [MIT](LICENSE)

See the [publication policy](policy.qmd) for what is and is not published.

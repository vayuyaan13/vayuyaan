# Atomic article publishing

Create a local branch from the latest `main` with a name beginning `publish-ready/`. Add the article, its required social preview JPEG, and any related changes to that branch. Push the branch only when it is ready to publish.

The publishing workflow validates the complete branch tree. If validation succeeds and the branch includes the current `main`, it publishes the branch changes as one commit on `main`. A missing preview, a failed site check, or a concurrent update to `main` prevents publication. Update the branch from the latest `main` before retrying.

The workflow uses the files provided on the branch and does not generate or replace previews. Direct pushes to `main` do not use this workflow.

## SEO preflight (required)
Install the pinned dependency with `python -m pip install -r scripts/requirements.txt`.
Run `python scripts/check_site.py`, `python -m unittest discover -s tests -p test_site_validation.py` and `python tests/test_atomic_publisher.py` before publishing.

Every indexable page must have a unique, fully decodable 1200×630 JPEG under 1 MB. Open Graph and X/Twitter must refer to the same raster preview, with correct dimensions, type and alt text. A featured WebP or larger hero is a distinct asset; do not copy its dimensions into social metadata. Generate the preview from original article artwork with `python scripts/prepare_social_preview.py assets/source.webp assets/social/article.jpg --description "Descriptive alt text"` (SVG sources require Inkscape).

The validator also checks canonical and social URLs, duplicate titles/descriptions/pixels, raster aspect ratios, local links including srcset, sitemap mirrors, and the published URL inventory. Add new published URLs to all four sitemap files and `scripts/published-urls.txt`; never remove existing URLs without an explicit migration.

Legacy one-off writers are archived in `.github/archived-workflows`. The replacement preview generator is manual and read-only: it returns an artifact without committing to main. Commit the article, preview and sitemap together, then use the validated publishing branch workflow. Never use separate automatic repair commits on main.

**Repository settings:** branch-source Pages can publish a direct main push before CI finishes. For an enforceable protection against human bypass, require the "Check SEO and site integrity" status check on main and disallow bypass/direct pushes in Settings → Branches or Rulesets. Alternatively, switch Pages to GitHub Actions and deploy only after validation. These settings require repository administrator access; the workflow alone cannot enforce them.

## Official social profiles

Every indexable page and the accessible Write for Us page must include the seven official social profiles exactly once in its footer and in each Vayuyaan Organization `sameAs` array. The validator enforces the canonical profile URLs defined in `scripts/check_site.py`. Keep unrelated authors and third-party technical references unchanged; redirects need no social footer.

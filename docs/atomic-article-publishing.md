# Atomic article publishing

Create a local branch from the latest `main` with a name beginning `publish-ready/`. Add the article, its required social preview JPEG, and any related changes to that branch. Push the branch only when it is ready to publish.

The publishing workflow validates the complete branch tree. If validation succeeds and the branch includes the current `main`, it publishes the branch changes as one commit on `main`. A missing preview, a failed site check, or a concurrent update to `main` prevents publication. Update the branch from the latest `main` before retrying.

The workflow uses the files provided on the branch and does not generate or replace previews. Direct pushes to `main` do not use this workflow.

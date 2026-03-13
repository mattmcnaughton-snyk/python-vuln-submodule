# shared_lib

This repo is used as a **git submodule** by the `git-sub-module` project.

It is currently added via a local path. To use a remote (e.g. GitHub):

1. Create a new repo on your Git host and push this content.
2. In the parent repo: `git config -f .gitmodules submodule.git-sub-module/shared_lib.url <new-url>`
3. Run `git submodule sync` and `git submodule update --init --recursive`.

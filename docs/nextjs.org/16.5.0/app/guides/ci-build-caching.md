---
source_url: https://nextjs.org/docs/app/guides/ci-build-caching
source_hash: sha256:0201badc7ea8a63ac2a4701c1108c9ea925ac2a002803823afe42daee544e634
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何配置持续集成（CI）构建缓存

为了提升构建性能，Next.js 会把缓存保存到 `.next/cache`，并在多次构建之间共享。

要在持续集成（CI）环境中利用这份缓存，需要配置你的 CI 工作流，使其能在多次构建之间正确保留缓存。

> 如果你的 CI 未配置为在多次构建之间保留 `.next/cache`，可能会看到 [No Cache Detected](https://nextjs.org/docs/messages/no-cache) 错误。

以下是一些常见 CI 提供商的缓存配置示例：

## Vercel

Next.js 缓存已自动为你配置好，无需任何操作。如果你在 Vercel 上使用 Turborepo，[在此了解更多](https://vercel.com/docs/monorepos/turborepo)。

## CircleCI

编辑 `.circleci/config.yml` 中的 `save_cache` 步骤，把 `.next/cache` 包含进去：

```yaml
steps:
  - save_cache:
      key: dependency-cache-{{ checksum "yarn.lock" }}
      paths:
        - ./node_modules
        - ./.next/cache
```

如果你没有 `save_cache` 配置项，请参阅 CircleCI 关于[设置构建缓存](https://circleci.com/docs/2.0/caching/)的文档。

## Travis CI

把以下内容添加或合并到 `.travis.yml` 中：

```yaml
cache:
  directories:
    - $HOME/.cache/yarn
    - node_modules
    - .next/cache
```

## GitLab CI

把以下内容添加或合并到 `.gitlab-ci.yml` 中：

```yaml
cache:
  key: ${CI_COMMIT_REF_SLUG}
  paths:
    - node_modules/
    - .next/cache/
```

## Netlify CI

配合 [`@netlify/plugin-nextjs`](https://www.npmjs.com/package/@netlify/plugin-nextjs) 使用 [Netlify 插件](https://www.netlify.com/products/build/plugins/)。

## AWS CodeBuild

把以下内容添加（或合并）到 `buildspec.yml` 中：

```yaml
cache:
  paths:
    - 'node_modules/**/*' # Cache `node_modules` for faster `yarn` or `npm i`
    - '.next/cache/**/*' # Cache Next.js for faster application rebuilds
```

## GitHub Actions

使用 GitHub 的 [actions/cache](https://github.com/actions/cache)，在工作流文件中添加以下步骤：

```yaml
uses: actions/cache@v4
with:
  # See here for caching with `yarn`, `bun` or other package managers https://github.com/actions/cache/blob/main/examples.md or you can leverage caching with actions/setup-node https://github.com/actions/setup-node
  path: |
    ~/.npm
    ${{ github.workspace }}/.next/cache
  # Generate a new cache whenever packages or source files change.
  key: ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-${{ hashFiles('**/*.js', '**/*.jsx', '**/*.ts', '**/*.tsx') }}
  # If source files changed but packages didn't, rebuild from a prior cache.
  restore-keys: |
    ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-
```

## Bitbucket Pipelines

把以下内容添加或合并到 `bitbucket-pipelines.yml` 的顶层（与 `pipelines` 同级）：

```yaml
definitions:
  caches:
    nextcache: .next/cache
```

然后在流水线 `step` 的 `caches` 部分引用它：

```yaml
- step:
    name: your_step_name
    caches:
      - node
      - nextcache
```

## Heroku

使用 Heroku 的[自定义缓存](https://devcenter.heroku.com/articles/nodejs-support#custom-caching)，在顶层 package.json 中添加 `cacheDirectories` 数组：

```json title="package.json"
{
  "cacheDirectories": [".next/cache"]
}
```

## Azure Pipelines

使用 Azure Pipelines 的[缓存任务](https://docs.microsoft.com/en-us/azure/devops/pipelines/tasks/utility/cache)，在流水线 yaml 文件中、执行 `next build` 的任务之前的某个位置添加以下任务：

```yaml
- task: Cache@2
  displayName: 'Cache .next/cache'
  inputs:
    key: next | $(Agent.OS) | yarn.lock
    path: '$(System.DefaultWorkingDirectory)/.next/cache'
```

## Jenkins (Pipeline)

使用 Jenkins 的 [Job Cacher](https://www.jenkins.io/doc/pipeline/steps/jobcacher/) 插件，在 `Jenkinsfile` 中原本运行 `next build` 或 `npm install` 的位置添加以下构建步骤：

```yaml
stage("Restore npm packages") {
    steps {
        // Writes lock-file to cache based on the GIT_COMMIT hash
        writeFile file: "next-lock.cache", text: "$GIT_COMMIT"

        cache(caches: [
            arbitraryFileCache(
                path: "node_modules",
                includes: "**/*",
                cacheValidityDecidingFile: "package-lock.json"
            )
        ]) {
            sh "npm install"
        }
    }
}
stage("Build") {
    steps {
        // Writes lock-file to cache based on the GIT_COMMIT hash
        writeFile file: "next-lock.cache", text: "$GIT_COMMIT"

        cache(caches: [
            arbitraryFileCache(
                path: ".next/cache",
                includes: "**/*",
                cacheValidityDecidingFile: "next-lock.cache"
            )
        ]) {
            // aka `next build`
            sh "npm run build"
        }
    }
}
```

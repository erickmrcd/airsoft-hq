FROM node:22.21.1-bookworm-slim AS base

ENV PNPM_HOME="/pnpm"
ENV PATH="$PNPM_HOME:$PATH"

RUN corepack enable && corepack prepare pnpm@10.22.0 --activate

WORKDIR /workspace

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
COPY apps/web/package.json apps/web/package.json
COPY packages/contracts/package.json packages/contracts/package.json

RUN pnpm install --frozen-lockfile --filter @airsoft-hq/web...

COPY apps/web apps/web
COPY packages/contracts packages/contracts

FROM base AS development

ENV HOST=0.0.0.0
ENV PORT=3000

CMD ["pnpm", "--filter", "@airsoft-hq/web", "dev", "--host", "0.0.0.0"]

FROM base AS build

RUN pnpm --filter @airsoft-hq/web build

FROM node:22.21.1-bookworm-slim AS production

ENV HOST=0.0.0.0
ENV PORT=3000
ENV NODE_ENV=production

RUN groupadd --system app && useradd --system --gid app --home-dir /app app

WORKDIR /app

COPY --from=build --chown=app:app /workspace/apps/web/.output ./

USER app

EXPOSE 3000

CMD ["node", "server/index.mjs"]

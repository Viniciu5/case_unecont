# ------------- build -------------
FROM docker.io/node:lts-alpine AS build

WORKDIR /app

RUN apk add --no-cache openssl

COPY . .

RUN npm ci

RUN npx prisma generate && npx nx build api

# ------------- runtime -------------
FROM docker.io/node:lts-alpine AS runtime

ENV PORT=3000
ENV NODE_ENV=production
ENV JWT_SECRET=secret-placeholder
ENV DATABASE_URL=postgresql://placeholder

WORKDIR /app

RUN addgroup --system api && \
          adduser --system -G api api

RUN apk add --no-cache openssl

COPY --from=build /app/dist/api ./api

RUN npm --prefix api ci --omit=dev

COPY --from=build /app/node_modules/.prisma ./api/node_modules/.prisma
COPY --from=build /app/node_modules/@prisma/client ./api/node_modules/@prisma/client

RUN chown -R api:api .

USER api

CMD ["node", "api"]

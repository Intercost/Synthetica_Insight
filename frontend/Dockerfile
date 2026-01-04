FROM node:18-alpine AS builder
WORKDIR /app
COPY package.json yarn.lock ./ 
RUN yarn install --frozen-lockfile
COPY . .
ENV NEXT_TELEMETRY_DISABLED 1
RUN yarn build

FROM node:18-alpine AS runner
WORKDIR /app
ENV NODE_ENV production
# Uncomment and populate if you use environment variables at runtime
# ENV NEXT_PUBLIC_GRAPHQL_API_URL=http://localhost:8000/graphql 
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/public ./public
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./

EXPOSE 3000
CMD ["yarn", "start"]
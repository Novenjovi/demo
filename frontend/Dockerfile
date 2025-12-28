FROM node:20-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --silent
COPY . .
RUN npm run tailwind:build || true
RUN npm run build || true
FROM nginx:stable-alpine
COPY --from=build /app/dist/adaptive-frontend-angular19 /usr/share/nginx/html
EXPOSE 80
CMD ["nginx","-g","daemon off;"]

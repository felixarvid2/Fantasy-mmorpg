FROM node:22-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY server server
COPY shared shared
COPY client client
RUN mkdir -p data && chown node data
USER node
ENV PORT=8080
EXPOSE 8080
VOLUME /app/data
CMD ["node", "server/index.js"]

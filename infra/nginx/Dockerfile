FROM nginx:1.27-alpine

RUN rm -f /etc/nginx/conf.d/default.conf

COPY infra/nginx/nginx.conf /etc/nginx/conf.d/nexora.conf
COPY backend/app/static /usr/share/nginx/html/static

EXPOSE 8080

HEALTHCHECK --interval=15s --timeout=5s --start-period=10s --retries=3 \
    CMD wget -qO- http://127.0.0.1:8080/api/health > /dev/null 2>&1 || exit 1

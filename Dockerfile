FROM debian:bookworm-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends bash cowsay fortune-mod fortunes-min netcat-openbsd tini \
 && rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

WORKDIR /app
COPY wisecow.sh .
RUN sed -i 's/\r$//' wisecow.sh && chmod +x wisecow.sh && chown -R 10001:10001 /app

USER 10001
EXPOSE 4499
ENTRYPOINT ["/usr/bin/tini", "-g", "--"]
CMD ["./wisecow.sh"]

FROM fluent/fluentd:v1.16-1
USER root

RUN gem install elasticsearch -v 7.17.0 --no-document && \
    gem install fluent-plugin-elasticsearch -v 4.3.3 --no-document

COPY fluent.conf /fluentd/etc/
USER fluent
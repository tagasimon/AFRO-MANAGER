# syntax=docker/dockerfile:1
# AfroManager image = the official ERPNext image + the afromanager app.
#
# Build context is this erp/ folder:
#   on the server:  deploy/build-on-server.sh
#   on GitHub:      .github/workflows/build-image.yml
# To move to a newer ERPNext, change BASE_IMAGE here and ERPNEXT_VERSION in the workflow.
ARG BASE_IMAGE=frappe/erpnext:v16.61.0
FROM ${BASE_IMAGE}

USER frappe
WORKDIR /home/frappe/frappe-bench

COPY --chown=frappe:0 . apps/afromanager

# 1. install the app's Python package into the bench environment
# 2. publish its images/CSS under /assets/afromanager (the image's entrypoint
#    links this assets folder into the sites volume on every start)
RUN uv pip install --quiet -e apps/afromanager --python env/bin/python \
 && ln -sfn /home/frappe/frappe-bench/apps/afromanager/afromanager/public assets/afromanager \
 && chmod -R g=u apps/afromanager

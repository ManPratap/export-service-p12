# exports

Generates customer exports (HTML reports for now) from the exports database.

- `service/exports/api.py`: small HTTP API, health check for the cluster
- `service/exports/worker.py`: takes export jobs from SQS, renders them and uploads the file to S3
- `db/schema.sql`: database tables
- `deploy/k8s/`: Kubernetes manifests for the `exports` namespace
- `deploy/apply.sh`: applies the manifests and restarts the pods. Every merge builds a new image and sets its tag in the manifests first
- `infra/terraform/`: AWS resources (database, queues, worker role, bucket). Applied from `main` on every merge, and changes made in the console are reverted

The `exports-db` secret (the database URL) is created by the platform team and isn't kept in this repo.

Run the tests with `PYTHONPATH=service pytest tests`.

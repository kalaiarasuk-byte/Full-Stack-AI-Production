from app.celery_worker import celery_app


@celery_app.task
def reindex_documents(tenant_id: int):

    print(f"Re-indexing tenant: {tenant_id}")

    # Fetch tenant documents
    # Generate embeddings
    # Update Qdrant vectors

    return {
        "status": "completed",
        "tenant_id": tenant_id
    }
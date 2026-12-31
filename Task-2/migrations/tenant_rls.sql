ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
ALTER TABLE documents FORCE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation_policy
ON documents
USING (
    tenant_id = current_setting('app.tenant_id', true)::INTEGER
)
WITH CHECK (
    tenant_id = current_setting('app.tenant_id', true)::INTEGER
);
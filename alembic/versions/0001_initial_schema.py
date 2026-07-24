from alembic import op
import sqlalchemy as sa
revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("username", sa.String(80), nullable=False, unique=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("is_admin", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))
    op.create_table("properties",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("address", sa.Text()),
        sa.Column("timezone", sa.String(64), nullable=False, server_default="America/Puerto_Rico"),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))
    op.create_table("utility_accounts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("property_id", sa.Integer(), sa.ForeignKey("properties.id", ondelete="CASCADE"), nullable=False),
        sa.Column("provider", sa.String(120), nullable=False),
        sa.Column("utility_type", sa.String(80), nullable=False),
        sa.Column("account_number", sa.String(120)),
        sa.Column("meter_number", sa.String(120)),
        sa.Column("unit", sa.String(32)),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))
    op.create_index("ix_utility_accounts_property_id", "utility_accounts", ["property_id"])
    op.create_table("bills",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("utility_account_id", sa.Integer(), sa.ForeignKey("utility_accounts.id", ondelete="CASCADE"), nullable=False),
        sa.Column("billing_start", sa.Date()),
        sa.Column("billing_end", sa.Date()),
        sa.Column("bill_date", sa.Date()),
        sa.Column("due_date", sa.Date()),
        sa.Column("total_amount", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("total_usage", sa.Numeric(14,3)),
        sa.Column("unit", sa.String(32)),
        sa.Column("status", sa.String(32), nullable=False, server_default="unpaid"),
        sa.Column("notes", sa.Text()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))
    op.create_table("bill_charges",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("bill_id", sa.Integer(), sa.ForeignKey("bills.id", ondelete="CASCADE"), nullable=False),
        sa.Column("description", sa.String(255), nullable=False),
        sa.Column("amount", sa.Numeric(12,2), nullable=False),
        sa.Column("category", sa.String(80)))
    op.create_table("attachments",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("bill_id", sa.Integer(), sa.ForeignKey("bills.id", ondelete="CASCADE"), nullable=False),
        sa.Column("stored_filename", sa.String(255), nullable=False),
        sa.Column("original_filename", sa.String(255), nullable=False),
        sa.Column("sha256", sa.String(64), nullable=False, unique=True),
        sa.Column("mime_type", sa.String(120)),
        sa.Column("ocr_status", sa.String(32), nullable=False, server_default="pending"),
        sa.Column("uploaded_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))
    op.create_table("settings",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("key", sa.String(120), nullable=False, unique=True),
        sa.Column("value", sa.Text()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()))

def downgrade():
    for name in ["settings","attachments","bill_charges","bills","utility_accounts","properties","users"]:
        op.drop_table(name)

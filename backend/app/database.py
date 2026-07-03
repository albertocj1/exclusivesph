from supabase import create_client, Client
from app.config import settings

if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
    raise RuntimeError(
        "Critical Error: Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY in your .env file."
    )

supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
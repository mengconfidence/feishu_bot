import os

# Feishu
FEISHU_APP_ID = os.environ.get("FEISHU_APP_ID", "cli_a977ee679cba9cd2")
FEISHU_APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "drlRjYX6oDhJrGbFTB8H1cxTEPtgvaAX")

# mimo API (Anthropic compatible)
MIMO_API_KEY = os.environ.get("MIMO_API_KEY", "tp-czmhdam3flgrfyhkz3cmsg9lidhrvog1kv3qart9o6031t39")
MIMO_BASE_URL = os.environ.get("MIMO_BASE_URL", "https://token-plan-cn.xiaomimimo.com/anthropic")
MIMO_MODEL = os.environ.get("MIMO_MODEL", "claude-sonnet-4-20250514")

# Feishu API
FEISHU_TOKEN_URL = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
FEISHU_MESSAGE_URL = "https://open.feishu.cn/open-apis/im/v1/messages"

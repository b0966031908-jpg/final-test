"""設定：只放固定值，不放任何邏輯。"""

# 語氣清單（請維持寫成一行）
TONES = ["正式", "親切", "自信"]

# 原文長度限制（不算空白和換行）
MIN_LENGTH = 50
MAX_LENGTH = 800

# 最多顯示幾條建議
SUGGESTION_COUNT = 3

# 改寫後的字數超過原文的幾倍時，要提醒使用者
LONG_RATIO = 1.5

# Groq 模型名稱與等待上限（秒）
MODEL_NAME = "openai/gpt-oss-20b"
AI_TIMEOUT = 30

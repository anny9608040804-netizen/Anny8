# === 程式碼文件開頭部分，確保有這兩行 ===
import os
from PIL import Image
# ... (其他 import) ...

# === 工具函式 ===
# ... (其他函式保持不變) ...

# 【替換此函式】
def generate_ai_image_logic(prompt: str) -> Image.Image | None:
    """
    呼叫 Gemini API 進行圖像生成。
    """
    try:
        # ⚠️ 確保您已安裝 'google-genai' 庫並設定 GEMINI_API_KEY
        from google import genai
        from google.genai import types

        # 初始化客戶端 (SDK會自動尋找 GEMINI_API_KEY 環境變數)
        client = genai.Client()

        st.info(f"正在向 Gemini 提交圖像生成任務，提示詞：{prompt}")
        
        # 組合 Neon Style 的背景圖提示詞，並指定風格
        full_prompt = (
            f"A vibrant, highly detailed, 8K image of a cryptocurrency news background. "
            f"The image should feature neon lighting, glowing trading charts, and abstract blockchain elements. "
            f"Style is 'Neon Cyberpunk'. No text, no logos, clean edges. "
            f"The central theme is: {prompt}"
        )
        
        # 呼叫 Gemini 的圖像生成服務
        result = client.models.generate_images(
            model='imagen-3.0-generate-002',  # 建議使用 Imagen 3.0 或更新的模型
            prompt=full_prompt,
            config=types.GenerateImagesConfig(
                number_of_images=1,
                output_mime_type="image/png",
                aspect_ratio="16:9" # 或 "4:3"
            )
        )
        
        if result.generated_images:
            # 成功生成圖片後，將 Base64 數據轉換為 PIL.Image 物件
            img_data = result.generated_images[0].image.image_bytes
            return Image.open(io.BytesIO(img_data))
        
        # 如果 API 返回但沒有圖片
        st.error(f"Gemini 圖像生成失敗：API 未返回圖片。提示詞可能違規或請求超時。")
        return None

    except ImportError:
        st.error("錯誤：請安裝 'google-genai' 庫。運行 pip install google-genai")
        return None
    except Exception as e:
        # 處理 API Key 錯誤或網絡錯誤
        if "API Key" in str(e) or "authentication" in str(e):
             st.error("錯誤：請檢查 GEMINI_API_KEY 環境變數是否已正確設定，或金鑰是否有效。")
        else:
             st.error(f"Gemini 圖像生成發生錯誤: {e}")
        return None

# === 介面邏輯 (確保您在檔案開頭有 import os) ===
# ... (Streamlit 介面邏輯保持不變) ...

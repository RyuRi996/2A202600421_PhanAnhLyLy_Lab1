"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"
OPENAI_APIKEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_APIKEY)


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    
    start_time = time.perf_counter()

    try:
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            top_p=top_p,
            max_tokens=max_tokens
        )
        latency = time.perf_counter() - start_time
        response_text = response.choices[0].message.content
        
        return response_text, latency

    except Exception as e:
        print(f"Đã xảy ra lỗi: {e}")
        return "", 0.0
 

# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    
    return call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )
# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:

    gpt4o_text, gpt4o_lat = call_openai(prompt)
    mini_text, mini_lat = call_openai_mini(prompt)

    word_count = len(gpt4o_text.split())
    estimated_tokens = word_count / 0.75
    gpt4o_cost = (estimated_tokens / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": gpt4o_text,
        "mini_response": mini_text,
        "gpt4o_latency": gpt4o_lat,
        "mini_latency": mini_lat,
        "gpt4o_cost_estimate": round(gpt4o_cost, 6)
    }
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float  (estimated USD for the response)

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
        (0.75 words ≈ 1 token is a rough approximation)
    """
    # TODO: call call_openai and call_openai_mini, assemble and return the dict
    raise NotImplementedError("Implement compare_models")

def streaming_chatbot() -> None:
    """
    Chạy một chatbot tương tác trong terminal với cơ chế stream và lưu lịch sử.
    """
    # Khởi tạo danh sách lịch sử trò chuyện
    history = []
    
    print("--- Chatbot OpenAI (Streaming Mode) ---")
    print("Nhập 'quit' hoặc 'exit' để dừng cuộc trò chuyện.\n")

    while True:
        # 1. Nhận input từ người dùng
        user_input = input("Bạn: ").strip()

        # 2. Kiểm tra điều kiện thoát
        if user_input.lower() in ["quit", "exit"]:
            print("Tạm biệt!")
            break

        if not user_input:
            continue

        # 3. Thêm tin nhắn của người dùng vào lịch sử
        history.append({"role": "user", "content": user_input})

        # 4. Gọi API với stream=True
        try:
            print("Trợ lý: ", end="", flush=True)
            
            stream = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=history,
                temperature= 1.5 ,# Gửi toàn bộ lịch sử (đã được trim)
                stream=True,
            )

            # 5. Duyệt qua từng chunk và in ra terminal
            full_assistant_reply = ""
            for chunk in stream:
                # Lấy nội dung từ delta (có thể là chuỗi rỗng)
                delta_content = chunk.choices[0].delta.content or ""
                print(delta_content, end="", flush=True)
                full_assistant_reply += delta_content
            
            print("\n") # Xuống dòng sau khi stream kết thúc

            # 6. Lưu phản hồi của trợ lý vào lịch sử
            history.append({"role": "assistant", "content": full_assistant_reply})

            # 7. Duy trì lịch sử: Chỉ giữ lại 3 lượt gần nhất theo yêu cầu
            # Lưu ý: "history[-3:]" sẽ lấy 3 tin nhắn cuối cùng (có thể bao gồm cả user và assistant)
            if len(history) > 3:
                history = history[-3:]

        except Exception as e:
            print(f"\nĐã xảy ra lỗi: {e}")
            break
# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    """
    Thực thi hàm fn(). Nếu lỗi, thử lại tối đa max_retries lần với độ trễ tăng dần.
    """
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            # Nếu đã hết lượt thử, ném ra lỗi cuối cùng
            if attempt == max_retries:
                print(f"Đã thử {max_retries} lần nhưng vẫn thất bại.")
                raise e
            
            # Tính toán độ trễ: base_delay * 2^attempt
            delay = base_delay * (2 ** attempt)
            print(f"Lỗi: {e}. Đang thử lại sau {delay:.2f} giây... (Lần {attempt + 1})")
            time.sleep(delay)

# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Chạy compare_models cho từng prompt trong danh sách.
    """
    results = []
    for prompt in prompts:
        # Gọi hàm so sánh đã viết ở Task 3
        result = compare_models(prompt)
        # Bổ sung thêm prompt gốc vào kết quả để dễ truy vết
        result["prompt"] = prompt
        results.append(result)
    return results

# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Chạy compare_models cho từng prompt trong danh sách.
    """
    results = []
    for prompt in prompts:
        # Gọi hàm so sánh đã viết ở Task 3
        result = compare_models(prompt)
        # Bổ sung thêm prompt gốc vào kết quả để dễ truy vết
        result["prompt"] = prompt
        results.append(result)
    return results

# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Định dạng kết quả so sánh thành bảng văn bản dễ đọc.
    """
    if not results:
        return "Không có dữ liệu để hiển thị."

    # Định nghĩa tiêu đề và độ rộng cột
    header = f"{'Prompt':<40} | {'GPT-4o Resp':<40} | {'Mini Resp':<40} | {'4o Lat':<8} | {'Mini Lat':<8}"
    separator = "-" * len(header)
    
    table_rows = [header, separator]

    for res in results:
        # Hàm bổ trợ để cắt ngắn văn bản quá dài
        def truncate(text, length=37):
            text = text.replace("\n", " ") # Loại bỏ xuống dòng để bảng không bị vỡ
            return (text[:length] + "...") if len(text) > length else text

        prompt_txt = truncate(res.get("prompt", ""))
        g4o_txt = truncate(res.get("gpt4o_response", ""))
        mini_txt = truncate(res.get("mini_response", ""))
        g4o_lat = f"{res.get('gpt4o_latency', 0):.2f}s"
        mini_lat = f"{res.get('mini_latency', 0):.2f}s"

        row = f"{prompt_txt:<40} | {g4o_txt:<40} | {mini_txt:<40} | {g4o_lat:<8} | {mini_lat:<8}"
        table_rows.append(row)

    return "\n".join(table_rows)

if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()

# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

### temperature = 0
Một sự thật thú vị về Việt Nam là đất nước này có một trong những hệ thống hang động lớn nhất thế giới, đó là hang Sơn Đoòng. Nằm trong Vườn quốc gia Phong Nha-Kẻ Bàng ở tỉnh Quảng Bình, hang Sơn Đoòng được phát hiện vào năm 1991 bởi một người dân địa phương và được công nhận là hang động lớn nhất thế giới vào năm 2009. Hang có chiều dài hơn 5 km, cao 200 m và rộng 150 m, đủ lớn để chứa cả một tòa nhà chọc trời 40 tầng. Bên trong hang có cả một hệ sinh thái riêng với rừng cây, sông ngầm và các loài động thực vật độc đáo.

### temperature = 0.5
Một sự thật thú vị về Việt Nam là đất nước này có một trong những hang động lớn nhất thế giới, đó là hang Sơn Đoòng. Hang Sơn Đoòng nằm trong Vườn quốc gia Phong Nha-Kẻ Bàng, tỉnh Quảng Bình. Được phát hiện vào năm 1991 bởi một người dân địa phương tên là Hồ Khanh và được khám phá kỹ lưỡng bởi các nhà thám hiểm hang động người Anh vào năm 2009, hang Sơn Đoòng có chiều dài hơn 5 km, cao 200 m và rộng 150 m. Hang động này có cả một hệ sinh thái riêng với rừng cây và sông ngầm bên trong. Sơn Đoòng đã thu hút sự chú ý của nhiều nhà thám hiểm và du khách từ khắp nơi trên thế giới.

### temperature = 1.0
Một sự thật thú vị về Việt Nam là đất nước này là nơi sản xuất hạt tiêu lớn nhất thế giới. Việt Nam chiếm khoảng 40% tổng sản lượng hạt tiêu toàn cầu. Các tỉnh như Bình Phước, Đắk Lắk, và Gia Lai là những vùng nổi tiếng với việc trồng loại gia vị này. Hạt tiêu Việt Nam không chỉ đáp ứng nhu cầu trong nước mà còn được xuất khẩu đi nhiều quốc gia trên thế giới, đóng góp quan trọng vào nền kinh tế quốc gia.


### temperature = 1.5
Một sự thật thú vị về Việt Nam là nước này là nơi duy trì lễ hội độc đáo về voi, gọi là "Lễ hội Đua Voi". Lễ hội này được tổ chức chủ yếu tại các vùng nông thôn và cao nguyên miền Trung, đặc biệt là ở Buôn Đôn, tỉnh Đắk Lắk. Tại lễ hội, những chú voi được đưa vào tham gia chạy đua, thi bơi và thực hiện nhiều hoạt động khác nhau. Đây không chỉ là một sự kiện giải trí mà còn là dịp để người dân tôn vinh và tri ân vai trò của voi trong đời sống và lao động sản xuất của người dân địa phương hàng thế kỷ qua.

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Khi temperature tăng thì tính ngẫu nhiên càng tăng theo khiến cho sự đa dạng nội dung cũng tăng theo, ở 0-0.5 thì chỉ bám sát 1 nội dung nhưng khi tăng từ 1-1.5 thì nội dung văn bản đã đa dạng hơn.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Tôi sẽ để tamperature ở mức 0.2-0.4 để đảm bảo AI bám sát với dữ liệu thực tế, trách cho việc AI tự biên tự chế ra các thông tin sai lệch

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> Dựa trên đơn giá $0,010/1k$ token cho GPT-4o và $0,0006/1k$ token cho GPT-4o-mini thì:
* Tổng số token mỗi ngày: $10.000 \text{ người} * 3 \text{ lần} * 350 \text{ token} = 10.500.000 \text{ token}$.
* Chi phí GPT-4o: $\frac{10.500.000}{1.000} \times 0,010 = 105 \text{ USD/ngày}$.
* Chi phí GPT-4o-mini: $\frac{10.500.000}{1.000} \times 0,0006 = 6,3 \text{ USD/ngày}$.
> Kết luận: GPT-4o đắt hơn GPT-4o-mini khoảng 16,67 lần.
* Nếu tính theo tháng (30 ngày), bạn sẽ phải chi 3.150 USD cho GPT-4o so với chỉ 189 USD cho GPT-4o-mini.

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> Trường hợp GPT-4o xứng đáng với chi phí cao:
Đó là khi bạn cần khả năng lập luận phức tạp và độ chính xác tuyệt đối:
* Ví dụ: một chatbot tư vấn kĩ thuật về động cơ oto thông qua các tài liệu đi kèm, Những tác vụ chuyên sâu về phân tích và sai số cần phải chuẩn xác nhất yêu cầu Model phải hiểu mối liên kết logic đa tầng -> model nhỏ không đáp ứng được -> chi phí cao chính là bảo hiểm cho chất lượng đầu ra

>Trường hợp GPT-4o-mini là lựa chọn tốt hơn:
Đó là khi bạn cần tốc độ và quy mô (scale) cho các tác vụ đơn giản, lặp đi lặp lại.
* Ví dụ: Chatbot phân loại đánh giá của người dùng, tóm tắt hội thoại ngắn, dịch các câu giao tiếp cơ bản -> sử dụng GPT-4o-mini là lựa chọn tối ưu cho chi phí và độ mượt

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming quan trọng nhất trong các ứng dụng tương tác trực tiếp giữa người và máy (như Chatbot, trợ lý ảo) vì nó giúp tối ưu "độ trễ cảm nhận" (perceived latency), thay vì phải để người dùng phải chờ đợi và thắc mắc liệu câu hỏi của mình có được xử lý hay không thì việc hiện từng từ (token) giúp người dùng theo dõi được quá trình xử lý, đọc và nắm bắt thông tin mượt mà hơn. Ngược lại Non-streaming phù hợp với việc xử lý dữ liệu ngầm như phân loại văn bản (sentiment analysis), hoặc khi bạn cần trích xuất dữ liệu có cấu trúc (JSON) để đưa và 1 hệ quy trình lập trình khác, việc nhận được một "khối dữ liệu" hoàn chỉnh, sạch sẽ để máy tính xử lý tiếp quan trọng hơn nhiều so với việc thấy nó hình thành từng chút một.

## Danh Sách Kiểm Tra Nộp Bài
- [✅] Tất cả tests pass: `pytest tests/ -v`
- [✅] `call_openai` đã triển khai và kiểm thử
- [✅] `call_openai_mini` đã triển khai và kiểm thử
- [✅] `compare_models` đã triển khai và kiểm thử
- [✅] `streaming_chatbot` đã triển khai và kiểm thử
- [✅] `retry_with_backoff` đã triển khai và kiểm thử
- [✅] `batch_compare` đã triển khai và kiểm thử
- [✅] `format_comparison_table` đã triển khai và kiểm thử
- [✅] `exercises.md` đã điền đầy đủ
- [✅] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 

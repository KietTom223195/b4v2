# Mô Phỏng Giải Thuật Di Truyền (Genetic Algorithm Playground)

Dự án này là một ứng dụng trực quan hóa sinh động **Giải thuật Di truyền (Genetic Algorithm)** để giải quyết hai bài toán kinh điển: **Khỉ gõ chữ (Shakespeare's Monkey)** và **Người bán hàng (Travelling Salesperson Problem - TSP)** tối ưu hóa tour du lịch Việt Nam.

---

## 📂 Giới Thiệu Cấu Trúc Mã Nguồn

Dự án gồm hai phần chính: mã nguồn Web trực quan hóa (React + TypeScript) và mã nguồn Python độc lập chạy console.

### Các tệp tin quan trọng:
* **`du_lich_ga.py`**: Mã nguồn Python chạy độc lập bằng console giải quyết Bài tập lớn tối ưu hóa lộ trình 10 địa điểm du lịch Việt Nam (code tay thuần không dùng thư viện ngoài).
* **`src/components/TspSimulator.tsx`**: Component giao diện trực quan hóa bài toán người bán hàng (TSP). Vẽ song song lộ trình tối ưu và lộ trình đang lai ghép.
* **`src/components/MonkeySimulator.tsx`**: Component giao diện trực quan hóa bài toán khỉ gõ chữ kèm phòng thí nghiệm lai ghép gen (Crossover Lab).
* **`src/components/GeminiAssistant.tsx`**: Trợ lý AI tích hợp mô hình Gemini 2.5 Flash hỗ trợ chat hỏi đáp lý thuyết di truyền.
* **`src/utils/gaTsp.ts`**: Các hàm tính toán logic của GA cho TSP (khởi tạo quần thể, lai ghép OX/PMX, đột biến đảo đoạn/hoán đổi...).
* **`src/utils/gaMonkey.ts`**: Các hàm tính toán logic của GA cho bài toán khỉ gõ chữ.

---

## 🚀 Hướng Dẫn Cách Chạy

### 1. Hướng dẫn chạy giao diện Web mô phỏng

**Yêu cầu:** Máy tính cần cài đặt sẵn [Node.js](https://nodejs.org/).

1. Mở Terminal tại thư mục dự án và cài đặt các thư viện cần thiết:
   ```bash
   npm install
   ```

2. Khởi chạy ứng dụng Web ở chế độ phát triển:
   ```bash
   npm run dev
   ```

3. Mở trình duyệt web của bạn và truy cập địa chỉ:
   ```text
   http://localhost:3000
   ```

*(Lưu ý: Nếu muốn sử dụng Trợ lý AI Gemini, bạn có thể tạo API Key miễn phí tại Google AI Studio rồi dán vào khung cấu hình trên giao diện Web).*

---

### 2. Hướng dẫn chạy mã nguồn Python bài tập lớn

Chạy trực tiếp file script bằng python trên console:
```bash
python du_lich_ga.py
```
Màn hình sẽ hiển thị lộ trình và khoảng cách tối ưu qua các thế hệ từ 1 đến 500.

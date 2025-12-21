# Lab 2 – Khai phá luật kết hợp với Apriori & FP-Growth  
**Môn học:** Khai Phá Dữ Liệu 

**Sinh viên thực hiện:** Nguyễn Văn Huy

**Thuật toán chính:** FP-Growth  

**Trọng tâm:** Post-processing, so sánh thuật toán và insight kinh doanh

---

## 1. Mục tiêu của Lab 2

Mục tiêu của Lab 2 là giúp em:

- Hiểu và triển khai **pipeline khai phá luật kết hợp** từ dữ liệu bán lẻ thực tế.
- So sánh hai thuật toán **Apriori** và **FP-Growth** về:
  - Số lượng luật sinh ra
  - Thời gian chạy
  - Độ nhạy với tham số
- Thực hiện **trực quan hóa kết quả** khai phá luật.
- Rút ra **insight kinh doanh có ý nghĩa**, tránh dừng lại ở mức độ thuật toán.
- Mở rộng phân tích bằng **hậu xử lý có trọng số (weighted post-processing)** để phản ánh giá trị doanh thu.

Lab không yêu cầu tối ưu thuật toán, mà tập trung vào **tư duy phân tích, so sánh và diễn giải kết quả**.

---

## 2. Dữ liệu sử dụng

- Dataset: **Online Retail Dataset**
- Phạm vi: Các giao dịch tại **United Kingdom**
- Các trường chính:
  - InvoiceNo
  - Description
  - Quantity
  - UnitPrice
  - InvoiceDate

Sau khi làm sạch, dữ liệu được dùng để tạo **basket dạng boolean** phục vụ khai phá luật.

---

## 3. Pipeline xử lý dữ liệu và khai phá luật

### 3.1 Pipeline tổng thể

Pipeline được triển khai theo thứ tự:

preprocessing_and_eda.ipynb
→ basket_preparation.ipynb
→ apriori_modelling.ipynb
→ fp_growth_modelling.ipynb
→ compare_apriori_fpgrowth.ipynb


Việc chạy pipeline được điều phối tự động thông qua file `run_papermill.py`.

---

### 3.2 Vai trò các thành phần chính

- **DataCleaner**  
  Làm sạch dữ liệu, loại bỏ giao dịch lỗi, tính doanh thu.

- **BasketPreparer**  
  Chuyển dữ liệu giao dịch sang dạng basket (invoice × product).

- **AssociationRulesMiner**  
  Sinh tập phổ biến và luật kết hợp bằng Apriori.

- **FPGrowthMiner**  
  Sinh tập phổ biến và luật kết hợp bằng FP-Growth (hiệu quả hơn khi dữ liệu lớn).

- **DataVisualizer**  
  Vẽ các biểu đồ phục vụ phân tích và so sánh.

- **run_papermill.py**  
  Điều phối việc chạy toàn bộ pipeline notebook theo thứ tự, giúp tái lập kết quả.

---

## 4. Thực nghiệm và so sánh Apriori – FP-Growth

Em tiến hành chạy Apriori và FP-Growth trên cùng một `basket_bool` với các tham số khác nhau:

- min_support
- min_confidence
- min_lift

### Nhận xét chính:

- Khi **min_support giảm**, số lượng tập phổ biến và luật tăng nhanh.
- **Apriori** tỏ ra kém hiệu quả khi số item lớn, dễ gặp vấn đề về bộ nhớ.
- **FP-Growth** chạy nhanh hơn và ổn định hơn với cùng tập tham số.
- Các luật có **lift cao nhưng support thấp** thường mang ý nghĩa kinh doanh tốt hơn các luật “ồn ào”.

---

## 5. Trực quan hóa kết quả

Em xây dựng các biểu đồ chính:

- **Bar chart**: phân bố lift / support của các luật nổi bật.
- **Scatter plot**:
  - Trục X: support
  - Trục Y: confidence
  - So sánh Apriori và FP-Growth.
- **Network graph**: thể hiện mối quan hệ giữa các sản phẩm trong luật kết hợp.

Các biểu đồ giúp làm rõ:
- Sự khác biệt về chất lượng luật giữa hai thuật toán.
- Hành vi mua sắm đi kèm của khách hàng.

---

## 6. Insight kinh doanh từ luật kết hợp

Từ các luật mạnh (support, confidence, lift phù hợp), em rút ra một số insight:

- Một số sản phẩm thường xuyên được mua kèm → phù hợp trưng bày chung.
- Có những luật xuất hiện ít nhưng liên quan đến sản phẩm giá trị cao → nên ưu tiên cross-selling.
- Các luật có support cao nhưng lift thấp thường chỉ phản ánh thói quen phổ biến, không tạo thêm nhiều giá trị.

Nếu là quản lý cửa hàng, em có thể:
- Tạo combo khuyến mãi.
- Gợi ý mua thêm (recommendation).
- Điều chỉnh tồn kho theo nhóm sản phẩm hay đi cùng nhau.

---

## 7. Chủ đề mở rộng: Category-level Weighted Insight

### 7.1 Mục tiêu

Thay vì phân tích ở mức sản phẩm, em mở rộng sang **mức danh mục (category-level)** nhằm trả lời:

- Nhóm danh mục nào “ồn ào” (nhiều luật nhưng giá trị thấp)?
- Nhóm danh mục nào “trầm nhưng chất” (ít luật nhưng doanh thu cao)?

### 7.2 Cách thực hiện

- Gán danh mục cho sản phẩm (Gift, Decoration, Kitchenware, …).
- Ánh xạ luật kết hợp sang cặp danh mục.
- So sánh:
  - Số lượng luật theo cặp danh mục.
  - Tổng doanh thu ước tính theo cặp danh mục.

### 7.3 Kết luận

- Một số cặp danh mục có nhiều luật nhưng doanh thu thấp → phù hợp chiến dịch kích cầu.
- Một số cặp danh mục có ít luật nhưng doanh thu cao → nên ưu tiên marketing và cross-selling.

---

## 8. Post-processing có trọng số (Weighted Rules)

### 8.1 Mục tiêu

Giữ nguyên FP-Growth, chỉ tập trung vào **hậu xử lý** nhằm bổ sung các chỉ số:

- weighted_support
- weighted_confidence
- weighted_lift

Các chỉ số này phản ánh **giá trị doanh thu**, không chỉ tần suất xuất hiện.

### 8.2 Triển khai

- Viết lớp `WeightedRulePostProcessor`.
- Ghép bảng luật với dữ liệu hóa đơn.
- Tính các chỉ số có trọng số dựa trên doanh thu.

### 8.3 Nhận xét

- Một số luật có lift thường cao nhưng weighted_lift thấp → “ồn ào”.
- Một số luật ít xuất hiện nhưng weighted_lift cao → giá trị kinh doanh lớn.
- Phân tích có trọng số giúp đưa ra quyết định sát thực tế hơn.

---

## 9. Kết luận chung

Qua Lab 2, em:

- Hiểu rõ pipeline khai phá luật kết hợp.
- So sánh được Apriori và FP-Growth cả về kỹ thuật lẫn ý nghĩa thực tế.
- Nhận thức được tầm quan trọng của **post-processing** và **diễn giải kinh doanh**.
- Thấy rõ rằng luật “nhiều” chưa chắc đã “tốt”, và luật “ít” đôi khi lại mang giá trị cao.

Lab giúp em chuyển từ tư duy “chạy thuật toán” sang tư duy **phân tích dữ liệu phục vụ quyết định kinh doanh**.

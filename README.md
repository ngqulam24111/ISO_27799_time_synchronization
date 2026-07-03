# API Lấy Thời gian Hệ thống (Time API Miniservice)

Miniservice này cung cấp một API RESTful đơn giản để truy vấn thời gian hiện tại của máy chủ/hệ thống. Ứng dụng được viết bằng **Python** sử dụng thư viện tiêu chuẩn `http.server` để đảm bảo hoạt động độc lập, không có thư viện phụ thuộc ngoài (không cần `pip install`), tránh lỗi biên dịch trên các môi trường máy chủ khác nhau.

## Yêu cầu hệ thống

* Máy chủ đã cài đặt Python 3 (hoạt động tốt với mọi phiên bản Python 3.x).
* Không yêu cầu cài thêm bất kỳ thư viện ngoài nào khác.

## Khởi chạy dịch vụ

Chạy trực tiếp file `app.py`:
```bash
python app.py
```
Dịch vụ sẽ được khởi chạy tại địa chỉ `http://localhost:8000`.

## Hướng dẫn sử dụng API

### Lấy thời gian hệ thống hiện tại
* **Endpoint**: `/api/time` hoặc `/`
* **Method**: `GET`
* **Định dạng trả về**: JSON

#### Ví dụ truy vấn bằng cURL:
```bash
curl http://localhost:8000/api/time
```

#### Phản hồi JSON mẫu:
```json
{
  "timestamp": 1783076123.456,
  "local_time": "2026-07-03T17:55:00.123456",
  "utc_time": "2026-07-03T10:55:00.123456+00:00",
  "timezone": "SE Asia Standard Time",
  "status": "success"
}
```

* **timestamp**: Thời gian dưới dạng Unix timestamp.
* **local_time**: Thời gian cục bộ hiện tại của máy chủ (ISO 8601).
* **utc_time**: Thời gian chuẩn UTC hiện tại của máy chủ (ISO 8601).
* **timezone**: Múi giờ hiện tại của máy chủ.
* **status**: Trạng thái phản hồi (`success`).

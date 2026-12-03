# Phân tích lỗi: trò chơi "Mã may mắn"

## 1. Chạy tay `reverse_code("ABC")`

Mã hiện tại:

```python
return code[0] + reverse_code(code[1:])
```

Bảng truy vết:

| Lời gọi | Gọi tiếp | Giá trị trả về khi quay lên |
|---|---|---|
| reverse_code("ABC") | reverse_code("BC") | "A" + "BC" = "ABC" |
| reverse_code("BC") | reverse_code("C") | "B" + "C" = "BC" |
| reverse_code("C") | reverse_code("") | "C" + "" = "C" |
| reverse_code("") | Không gọi tiếp | "" |

**Cách sửa phần ghép:**

Đổi thành:

```python
return reverse_code(code[1:]) + code[0]
```

**Giải thích:** Phải đảo phần còn lại trước, sau đó đưa ký tự đầu tiên xuống cuối chuỗi. Nếu đặt ký tự đầu tiên ở phía trước thì thứ tự chuỗi vẫn giữ nguyên.

## 2. Chạy tay `is_symmetric("7887")`

| Lời gọi | Chuỗi | Ghi chú |
|---|---|---|
| 1 | "7887" | Ký tự đầu và cuối đều là 7, gọi tiếp với "88" |
| 2 | "88" | Ký tự đầu và cuối đều là 8, gọi tiếp với "" |
| 3 | "" | Không thỏa len(code) == 1, truy cập code[0] và code[-1] gây IndexError |

**Lời gọi gây lỗi:** `is_symmetric("")`.

**Nguyên nhân:** Chuỗi rỗng không có ký tự ở vị trí 0 và -1. Mã hiện tại chỉ kiểm tra chuỗi có độ dài bằng 1, chưa xử lý chuỗi rỗng.

## 3. Vì sao "121" vẫn đúng; mã độ dài lẻ thử thêm

`is_symmetric("121")` vẫn đúng vì:

- Hai ký tự đầu và cuối đều là "1".
- Hàm tiếp tục kiểm tra chuỗi ở giữa là "2".
- Chuỗi "2" có độ dài 1 nên trả về True.
- Kết quả True được trả về lời gọi ban đầu.

Thử thêm mã `"123"`:

- Ký tự đầu là "1", ký tự cuối là "3".
- Hai ký tự khác nhau nên hàm trả về False ngay.

Như vậy, mã cũ xử lý được một số trường hợp độ dài lẻ nhưng bị lỗi với trường hợp độ dài chẵn.

## 4. Cơ sở mới; kiểm tra với "", "11", "12"

Sửa điều kiện cơ sở thành:

```python
if len(code) <= 1:
    return True
```

Kết quả kiểm tra:

| Mã | Cách xử lý | Kết quả |
|---|---|---|
| "" | Chuỗi rỗng, trả về True | True |
| "11" | Hai đầu giống nhau, tiếp tục kiểm tra chuỗi rỗng | True |
| "12" | Hai đầu khác nhau | False |

Điều kiện mới bao phủ cả chuỗi rỗng và chuỗi một ký tự.

## 5. Ba câu hỏi kiểm tra sau khi sửa

### Hàm reverse_code(code)

**Câu 1: Trường hợp cơ sở có trả đúng chưa?**

Có. Khi chuỗi rỗng, hàm trả về chuỗi rỗng. Đây chính là kết quả đảo ngược đúng.

**Câu 2: Từ kết quả bài toán nhỏ hơn, phần ghép ra kết quả đúng chưa?**

Có. Hàm đảo phần chuỗi còn lại trước rồi ghép ký tự đầu tiên vào cuối chuỗi.

**Câu 3: Mỗi lần gọi có tiến về trường hợp cơ sở không?**

Có. Mỗi lần gọi, chuỗi giảm đi một ký tự thông qua `code[1:]`, cuối cùng trở thành chuỗi rỗng.

### Hàm is_symmetric(code)

**Câu 1: Trường hợp cơ sở có trả đúng chưa?**

Có. Chuỗi rỗng và chuỗi một ký tự đều được xem là đối xứng nên trả về True.

**Câu 2: Từ kết quả bài toán nhỏ hơn, phần xử lý có đúng chưa?**

Có. Nếu ký tự đầu khác ký tự cuối thì trả về False. Nếu giống nhau thì tiếp tục kiểm tra phần giữa của chuỗi.

**Câu 3: Mỗi lần gọi có tiến về trường hợp cơ sở không?**

Có. Mỗi lần gọi, chuỗi giảm đi hai ký tự thông qua `code[1:-1]`, cuối cùng trở thành chuỗi rỗng hoặc chuỗi một ký tự.

## 6. Số lời gọi với mã dài k ký tự; mã 5.000 ký tự

**Hàm reverse_code(code):**

Mỗi lần gọi đệ quy loại bỏ một ký tự.

- Chuỗi dài k ký tự có tổng cộng k + 1 lời gọi, tính cả lời gọi với chuỗi rỗng.
- Với 5.000 ký tự sẽ có 5.001 lời gọi.

**Hàm is_symmetric(code):**

Mỗi lần gọi đệ quy loại bỏ hai ký tự.

- Số lời gọi tối đa là floor(k / 2) + 1, tính cả trường hợp cơ sở.
- Với 5.000 ký tự sẽ có tối đa 2.501 lời gọi.

**Lưu ý:** Python có giới hạn độ sâu đệ quy mặc định khoảng 1.000 lời gọi. Vì vậy, chuỗi 5.000 ký tự có thể gây RecursionError khi sử dụng hai hàm trên. Với mã giao dịch dài từ 1 đến 20 ký tự theo đề bài thì không gặp vấn đề này.

## 7. Bốn bộ dữ liệu kiểm thử cho is_symmetric

| Loại dữ liệu | Mã kiểm thử | Kết quả mong đợi | Kết quả sau sửa |
|---|---|---|---|
| Đối xứng độ dài lẻ | "12321" | True | True |
| Đối xứng độ dài chẵn | "7887" | True | True |
| Không đối xứng, chỉ khác ở giữa | "12341" | False | False |
| Mã rỗng | "" | True | True |

Giải thích mã `"12341"`: Hai ký tự ngoài cùng đều là 1 nhưng hai ký tự tiếp theo là 2 và 4 khác nhau nên kết quả là False.
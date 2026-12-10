# Phụ thuộc và song song

```mermaid
flowchart TD
 I[Intake và snapshot] --> G[Evidence policy gate]
 G --> S[S3 review toàn script]
 G --> F[S4 integrity]
 G --> M[Market evidence nếu được phép]
 S --> P[Packaging promise]
 S --> D[Channel decision]
 F --> D
 M --> D
 P --> D
 D --> R[Report và self/independent review có nhãn]
 R --> H[Human decision]
 H --> V[Validation/calibration sau khi có dữ liệu và quyền]
```

S3 và S4 có thể đọc cùng snapshot nhưng không ghi cùng file. Market acquisition chỉ chạy sau gate, có thể song song editorial nếu packet độc lập. Packaging cần script promises đã đọc; final decision đợi mandatory evidence. Không truyền raw market data chưa được phép vào reviewer. Shared evidence packet tối thiểu chứa references và đoạn được phép, không paste toàn corpus mỗi lần.

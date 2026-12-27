# Triển khai Vercel (chưa thử)
Cookie phiên là SameSite=Lax nên giao diện và API phải cùng một tên miền: dùng rewrite.
frontend/vercel.json (thay BACKEND):
    {"rewrites":[{"source":"/api/:path*","destination":"https://BACKEND/api/:path*"},{"source":"/(.*)","destination":"/index.html"}]}
Biến môi trường backend: DATABASE_URL, ENVIRONMENT=production, COOKIE_SECURE=true, FRONTEND_URL, CORS_ORIGINS, SMTP_*, MAIL_FROM.
Lưu ý: giới hạn đăng nhập sai nằm trong bộ nhớ, không đủ khi chạy serverless. Sau proxy, request.client.host có thể là IP của proxy.

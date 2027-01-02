# Design System

Nguồn token duy nhất: `frontend/src/styles/index.css` (`:root` cho light, `.dark` cho dark; theme chuyển bằng class `.dark` trên `<html>` qua `hooks/useTheme.ts`).

## Màu (token ngữ nghĩa)

| Token | Light | Dark | Dùng cho |
| --- | --- | --- | --- |
| `--bg` | `#f7f9fc` | `#0e1829` | Nền trang |
| `--surface` | `#fff` | `#121e33` | Card, sidebar, thanh điều hướng |
| `--soft` | `#e8efff` | `#203760` | Trạng thái chọn/active, nền phụ |
| `--hero` | `#dfeeff` | `#18365e` | Hero lời chào, banner trang chủ |
| `--ink` | `#152846` | `#eef4ff` | Chữ chính |
| `--muted` | `#49607d` | `#99aec9` | Chữ phụ, nhãn, chữ trên nền tối |
| `--line` | `#dce4ee` | `#304260` | Viền, đường phân cách |
| `--brand` | `#2155c7` | `#91bbff` | Thương hiệu, nút chính, liên kết, trạng thái active |
| `--on-brand` | `#fff` | `#081427` | Chữ/icon trên nền `--brand` |
| `--honey` | `#f59e0b` | `#fbbf24` | Điểm nhấn, viền focus, logo |

- Các biến được ánh xạ sang Tailwind v4 qua `@theme inline` (`bg-bg`, `text-ink`, `text-muted`, `border-line`, `bg-brand`, `text-on-brand`…).
- Không khai báo lại `:root` / `.dark` ở nơi khác trong file CSS; thêm token mới vào đúng block duy nhất ở đầu `index.css`.
- Dark mode dùng `@custom-variant dark (&:where(.dark, .dark *))` cho các modifier `dark:*`.
- Màu chữ/nền chính đạt tương phản WCAG AA ở cả hai theme. `color-scheme: dark` được bật trong `.dark`.

## Chữ & hình dạng

- Tiêu đề: **Bricolage Grotesque** (700, hỗ trợ variable weight tới 750); nội dung: **Be Vietnam Pro** (400/500/600), fallback `system-ui, sans-serif`.
- Tiêu đề `h1, h2`: `font-weight: 750`, `letter-spacing: -.025em`, `overflow-wrap: anywhere`.
- Bo góc: nút/ô nhập 12px (`rounded-xl`), card 16px (`rounded-2xl`), hero 26px (18px trên mobile), nút tròn badge.
- Nút chính (`buttonClass()`): class `action` thêm bóng đáy 3px, hover giảm sáng, active nhấn xuống 2px; tôn trọng `prefers-reduced-motion: reduce`.

## Bố cục & điều hướng

- `AppLayout` (`layouts/Layouts.tsx`): `.app-shell` dạng grid `232px | 1fr`.
  - Desktop `>= 960px`: sidebar `.side-panel` dính (`position: sticky`, cao `100dvh`), chia nhóm **Học mỗi ngày / Lộ trình / Tài khoản**; mục `Quản trị` chỉ hiện với role `admin`, `content_manager`, `moderator`.
  - Mobile `< 960px`: sidebar ẩn, dùng `.compact-bar` (sticky) + `<dialog class="nav-drawer">` native; đóng khi chọn link, bấm nền, nhấn Esc hoặc khi màn hình rộng ra `>= 960px`.
- `PublicLayout`: header `.public-head` (tối đa 1200px), nút đổi theme dạng icon có `aria-label`.
- Vùng nội dung `.workspace`: rộng tối đa 1160px, padding `clamp(20px, 3vw, 44px)` (18px/14px trên mobile).
- **Container query**: `.home` là container `home / inline-size`; `.home-grid` xếp 1 cột mặc định và chuyển 2 cột (`1fr | minmax(270px, 32%)`) khi container rộng `>= 780px`. Nhờ vậy ở viewport 960–1024px (đã trừ sidebar 232px) dashboard không bị ép cột hẹp.
- Breakpoint media còn lại: `max-width: 760px` (mobile: hero Landing xếp dọc, shortcut dạng cột, tab từ vựng 2 cột, panel padding 16px) và `max-width: 375px` (ẩn minh họa gấu trong hero Dashboard).
- Điểm nhận diện: logo gấu (`components/ui.tsx`), favicon `frontend/public/favicon.svg` (cùng hình gấu, nền xanh brand, mõm honey), minh họa gấu đọc sách `components/Bear.tsx` ở Landing và Dashboard.
- Cuộn trang: `hooks/useScrollRestoration.ts` (gắn trong `routes/AppRoutes.tsx`) lưu vị trí cuộn theo từng history entry; điều hướng mới về đầu trang, Back/Forward khôi phục vị trí cũ, `history.scrollRestoration = 'manual'`.

## Component & accessibility

- `components/ui.tsx`: `Logo`, `Button`/`buttonClass`, `Input`, `Card` (class `panel`), `Loading`, `EmptyState`, `Toast`, `Modal`.
- `components/Icon.tsx`: icon SVG nét 1.8, `aria-hidden`; nút chỉ có icon phải có `aria-label`.
- `components/Bear.tsx`: hình trang trí thuần CSS, `aria-hidden="true"`.
- Mọi vùng tương tác cao tối thiểu 44px, có `:focus-visible` viền honey 3px, tôn trọng `prefers-reduced-motion`.
- Trạng thái API trên Dashboard tách rõ `loading` / `error` (có nút **Thử lại**) / `success` (rỗng hay có dữ liệu), không hiển thị số liệu giả.

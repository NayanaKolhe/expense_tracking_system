# Expense Tracking System — Angular Frontend

An Angular 17 SPA for tracking personal expenses — login, record, analyze, and export.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Framework | Angular 17 |
| Language | TypeScript 5.2 |
| HTTP | Angular `HttpClient` |
| Forms | Angular Reactive Forms |
| Routing | Angular Router (lazy loading) |
| Auth | JWT stored in `localStorage` |
| PDF Export | `jsPDF` |
| Dev Proxy | `proxy.conf.json` |

---

## Project Structure

```
src/
├── environments/
│   ├── environment.ts           ← Dev settings (apiUrl, flags)
│   └── environment.prod.ts      ← Prod settings (swapped by ng build)
├── app/
│   ├── guards/auth.guard.ts     ← Protects /expenses/* routes
│   ├── models/expense.model.ts  ← Expense, ExpenseRequest interfaces
│   ├── types/index.ts           ← User, LoginRequest, AuthResponse
│   ├── services/
│   │   ├── auth.service.ts      ← JWT token, login, logout, headers
│   │   └── expense.service.ts   ← CRUD + response normalization
│   ├── pages/
│   │   ├── login/               ← Login + Register form
│   │   ├── dashboard/           ← List, edit, delete expenses
│   │   ├── add-expense/         ← Add expense form
│   │   ├── analytics/           ← Charts and spending stats
│   │   └── report/              ← Print / PDF export
│   ├── app.component.ts         ← Root shell, side nav, logout
│   ├── app.config.ts            ← provideRouter + provideHttpClient
│   ├── app.routes.ts            ← Top-level routes
│   └── environment.service.ts   ← Reads environment.ts, exposes apiUrl
├── main.ts                      ← bootstrapApplication entry point
proxy.conf.json                  ← Dev proxy: /api/* → localhost:8080
angular.json                     ← Build config + env file swap
```

---

## Application Flow

```
Browser loads app
  └─► main.ts → bootstrapApplication(AppComponent)
        └─► app.routes.ts evaluates URL
              ├── / or unknown  →  redirect to /login
              ├── /login        →  lazy load LoginModule
              └── /expenses/*   →  AuthGuard checks token
                                     ├── No token  →  redirect /login
                                     └── Token OK  →  lazy load ExpensesModule
                                                         ├── /dashboard
                                                         ├── /add
                                                         ├── /analytics
                                                         └── /report
```

### Step-by-Step User Journey

| Step | Action | Result |
|---|---|---|
| 1 | Open app | Redirect to `/login` |
| 2 | Login (username + password) | POST `/api/login` → JWT stored → go to `/expenses/dashboard` |
| 2a | Register instead | POST `/api/register` → success → switch to login form |
| 3 | Dashboard loads | GET `/api/expenses` → normalize → sort newest first |
| 4 | Edit expense | Popup form → PUT `/api/expenses/:id` → reload list |
| 5 | Delete expense | Confirm dialog → DELETE `/api/expenses/:id` → reload list |
| 6 | Add expense | Form → POST `/api/expenses` → redirect to dashboard |
| 7 | Analytics | GET expenses → apply date filter → category/monthly charts |
| 8 | Report | Filter expenses → total → Print or Export PDF |
| 9 | Logout | Clear token → navigate to `/login` |

---

## Flow Diagrams

Four PNG images are included in this project folder:

| File | What it shows |
|---|---|
| `flow_overall.png` | Full startup → routing → services → backend |
| `flow_auth.png` | Login · Register · JWT lifecycle · Logout |
| `flow_dashboard.png` | Dashboard CRUD + dev proxy data path |
| `flow_analytics_report.png` | Analytics charts · Report print/PDF |

---

## Configuration — Environment Settings

All settings are in one place:

```typescript
// src/environments/environment.ts  (development)
export const environment = {
  production: false,
  apiUrl: '/api',                        // proxied to localhost:8080
  appTitle: 'Expense Tracking System'
};

// src/environments/environment.prod.ts  (production)
export const environment = {
  production: true,
  apiUrl: 'https://your-backend.com',    // replace before deploying
  appTitle: 'Expense Tracking System'
};
```

`EnvironmentService` reads these values and exposes them as `readonly` properties.
All services inject `EnvironmentService` — no hardcoded URLs anywhere else.

---

## API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/api/login` | Login — returns JWT token | No |
| POST | `/api/register` | Register new user | No |
| GET | `/api/expenses` | Get all user expenses | Bearer token |
| POST | `/api/expenses` | Add new expense | Bearer token |
| PUT | `/api/expenses/:id` | Update expense | Bearer token |
| DELETE | `/api/expenses/:id` | Delete expense | Bearer token |

---

## CORS Handling

### Development (`ng serve`)
The Angular CLI proxy handles CORS — the browser never sees a cross-origin request.

```
Browser → GET /api/expenses → Angular Dev Server → proxy → GET /expenses → Python :8080
```

`proxy.conf.json` key settings:

| Setting | Value | Purpose |
|---|---|---|
| `target` | `http://localhost:8080` | Backend address |
| `changeOrigin` | `true` | Rewrites Host header |
| `pathRewrite` | `{ "^/api": "" }` | Strips /api prefix |

### Production (`ng build`)
The proxy is not used. The **backend must send CORS headers**:
```
Access-Control-Allow-Origin: https://your-frontend-domain.com
Access-Control-Allow-Headers: Authorization, Content-Type
```

---

## Data Normalization

`ExpenseService.getExpenses()` normalizes the raw API response **once**.
Components receive clean, consistent data — no repeated mapping needed.

| Raw API field | Normalized to | Type |
|---|---|---|
| `expense_date` or `date` | `date` | ISO string `YYYY-MM-DD` |
| `notes` or `description` | `description` | string |
| `amount` (string) | `amount` | number |

---

## Setup and Running

```bash
# Install dependencies
npm install

# Start dev server (proxy loaded automatically)
npm start
# App runs at http://localhost:4200

# Build for production (swaps environment.prod.ts automatically)
ng build

# Run tests
npm test
```

> Before production build, set `apiUrl` in `src/environments/environment.prod.ts`
> to your real backend URL.

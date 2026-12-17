# Lawn Designer Dashboard — FYP

A full-stack web application for planning, designing, and managing lawns.

## Stack
- **Frontend**: React + Vite + Tailwind CSS + Zustand + react-konva + three.js (@react-three/fiber, drei)
- **Backend**: Node.js + Express + MongoDB (Mongoose) + JWT Auth + Groq (AI design & plant chat)

## Quick Start

### 1. Prerequisites
- Node.js v18+
- MongoDB running locally on port 27017 (or a `MONGO_URI` pointing at a remote instance)

### 2. Install dependencies
```bash
cd backend && npm install
cd ../frontend && npm install
```

### 3. Configure environment
Create `backend/.env` with at least:
```
PORT=5000
MONGO_URI=mongodb://localhost:27017/lawn_designer
JWT_SECRET=some_long_random_string
JWT_EXPIRE=7d
NODE_ENV=development
GROQ_API_KEY=your_groq_api_key_here   # optional — enables AI Design + Plant Chat + task tips
```
The server checks these on startup and tells you exactly which key is missing if one isn't set.

### 4. Seed the plant database
```bash
cd backend
npm run seed
```

### 5. Start both servers
From the repo root, one command runs both:
```bash
npm run dev
```
Or in two separate terminals:
```bash
# Terminal 1 — backend
cd backend && npm run dev

# Terminal 2 — frontend
cd frontend && npm run dev
```

### 6. Open the app
Visit http://localhost:5173

## Features

- **Auth** — Register / Login / JWT-protected routes. Climate zone is auto-detected from your typed location (free Open-Meteo geocoding + a latitude-based rule table), with a manual override always available.
- **Dashboard** — Overview stats, recent projects, quick actions.
- **Projects** — Create, view, update, delete lawn projects. Climate zone + coordinates are detected the same way as registration.
- **Lawn Designer** — Full redesign, split into focused components (`frontend/src/pages/Designer/`):
  - Toolbar (Plants / Surfaces / Objects / Templates), Properties / Layers / Cost side panel, bottom status bar (zoom, cursor position in meters, grid/snap toggles).
  - react-konva 2D canvas with undo/redo, multi-select, right-click context menu, keyboard shortcuts (`?` for the list).
  - 2D/3D switch (three.js) sharing the same underlying data.
  - AI Design (Groq) generates a starter layout as normal, editable canvas items.
  - Design data is stored in meters (`designJSON: { version: 2, items: [...] }`); older pixel-based saves are migrated automatically on open — see `frontend/src/pages/Designer/CANVAS.md` for the full format.
  - "Finalize Design" validates the design, saves it, asks the two maintenance questions, builds the schedule, and only then moves the project to In Progress — never before all of that succeeds.
  - Garden beds, paths, paving, gravel and water features can be drawn directly on the canvas (drag a rectangle) and show up in both the 2D and 3D views and in the cost breakdown.
- **Live Cost Calculation** — The canvas's Cost tab updates in real time as you edit (lawn area, plants, objects, surfaces, installation, labour). The server recalculates and stores the authoritative total on every save — the client's number is never trusted.
- **Plant Catalog** — 37+ plants with filters by category, sun, water, climate zone, each with real maintenance data (watering/pruning/fertilizing frequency, fertilizer type, growth stages, best season, time per visit).
- **Recommendations** — Auto-suggest plants based on your climate zone.
- **Cost Estimator** — Itemised cost table with presets, packages, installation + labour estimate, print/save. "From Design" pulls the same server-computed numbers as the Designer's live Cost tab.
- **Automatic Maintenance Scheduling Engine** — The user answers exactly two questions (when are you free, which days); the backend decides everything else — see the dedicated section below.
- **Maintenance page** — Today list, weekly calendar, full task table with filters, manual add/edit always available alongside the auto-generated tasks, "Regenerate Schedule" to rebuild on demand.
- **Profile** — Update name, location (with the same climate auto-detection), design style.

## Project structure (backend highlights)
- `backend/utils/designCost.js` — authoritative cost calculation (mirrors `frontend/src/pages/Designer/utils/cost.js`).
- `backend/utils/plantCareDefaults.js` — derives sensible watering/pruning/fertilizing/fertilizer-type/growth-stage defaults for a plant when none are set explicitly.
- `backend/utils/climateZone.js` — latitude-based climate zone classifier used by `GET /api/climate`.
- `backend/config/maintenanceRules.js` — the single source of truth for every maintenance-scheduling number and rule (see below).
- `backend/services/designAnalyzer.js`, `needsEngine.js`, `scheduler.js` — the maintenance scheduling engine (see below).

## Maintenance Scheduling Engine

The user only ever answers two questions — **when are you usually free** (morning / evening / both) and **which days** — saved as `Project.maintenancePreferences`. Everything else (which plants need what, how often, how long each task takes, how tasks are grouped and placed) is decided entirely by the backend, from the actual saved design and the plant catalog. The frontend never computes or sends a schedule — it only displays what the backend returns.

### Pipeline (`backend/services/`)
1. **`designAnalyzer.js`** reads the project straight from the database: every plant on the canvas (counted by catalog `plantId`, with a documented stand-in profile for the older generic canvas kinds that aren't yet linked to a real catalog plant), the lawn area, whether a sprinkler/fountain is present, the project's climate zone, and its `startedAt` date (when it first moved to In Progress — this is the "day 0" every growth calculation counts from).
2. **`needsEngine.js`** turns that into a list of dated needs (water / fertilize / prune / mow) across an 8-week planning horizon, by applying the rules below.
3. **`scheduler.js`** groups those needs into a small number of real tasks and places each one on one of the user's free days, in their chosen time slot.

### Growth-stage rules (`config/maintenanceRules.js`)
Every plant's age is measured in weeks since the project's `startedAt`:

| Stage | Weeks | Watering | Fertilizing | Pruning |
|---|---|---|---|---|
| Establishing | 0–4 | ×0.5 interval (waters ~2× as often) | None for the first 2 weeks, then a light, infrequent feed (×2.5 interval) | Never |
| Growing | 5–16 | Normal interval | Normal interval — this is the plant's biggest feeding need | Never |
| Mature | 17+ | ×1.3 interval (waters less often) | ×1.5 interval (less frequent) | Starts here, on the plant's own `pruningFrequencyDays` |

A plant is **never pruned during its own flowering season** (`Plant.bestSeason`), and pruning never happens outside the mature stage.

### Climate and season rules
- Watering interval is also multiplied by climate zone (tropical/arid water more often, continental/polar less) and by the current season (derived from the calendar month — summer waters more often, winter less).
- **Fertilizing is blocked entirely** in extreme heat (arid zone + summer) or frost (polar/continental zone + winter) — the engine skips ahead and rechecks later rather than scheduling a feed that would harm the plant.
- A sprinkler or fountain on the canvas reduces (×1.6 interval) — but doesn't remove — manual watering tasks.
- The lawn itself always gets a weekly mowing task (every 3 weeks in winter), sized in minutes by its actual area.

### Grouping and placement (`scheduler.js`)
- Needs are grouped into one task per `type + day + level` (e.g. all "high water" plants due the same day become one "Water the garden — high water plants" task) — never one task per plant.
- At most ~3 tasks land on any single day; anything over that is folded into an existing task for that day rather than dropped.
- A task is only ever placed on a day the user marked free. If its natural due date isn't free, watering moves to the **nearest earlier** free day and fertilizing to the **nearest later** one — and never to a date before the project actually started.
- Watering and fertilizing never share the same time slot on the same day — if both are due and only one slot is free, fertilizing is pushed to the next free day.

### Keeping the plan accurate (STEP 5)
- **Completing a task** recomputes its *own* next occurrence by re-running the full engine from the plant's current growth stage — not a fixed "+7 days". Recurring tasks advance in place; their `lastCompletedDate` is what marks them as "already handled this cycle."
- **Changing the design** (adding/removing plants) while a project is In Progress automatically regenerates only the tasks that haven't been touched yet (`lastCompletedDate` still null) — anything the user already completed or advanced is left exactly as it is.
- **Finishing the plan**: once the 8-week horizon has fully passed and nothing that was due within it was left un-actioned, the project is automatically moved to `completed` (with `completedAt` set). This check never fires just because a schedule was generated, and a project's status is always independent of whether its maintenance schedule exists.

### Testing it yourself
```bash
cd backend
node scripts/needsEngine.test.js          # unit tests: growth-stage boundaries, establishing vs mature watering, no-fertilize window
node scripts/testMaintenanceSchedule.js   # prints a real 3-week schedule for 10 sample catalog plants + checks against the brief
```

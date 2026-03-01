# Application Guide

UNIQUE_ID_DOCS — searchable marker for telescope grep exercises
TELESCOPE_MARKER_DELTA — unique marker for grep practice

## Getting Started

This application provides a set of utilities for order processing and user
management. It is built as a set of ES modules that can be imported
individually.

## Installation

```bash
npm install telescope-practice
```

## Quick Start

```javascript
import { initApp } from "./src/app.js";
import { formatDate, slugify } from "./src/utils.js";

const app = initApp({
  apiUrl: "https://api.example.com/v2",
  timeout: 5000,
  retryCount: 3,
});

console.log(formatDate(new Date()));
console.log(slugify("Hello World Example"));
```

## API Reference

### `calculateTotal(price, taxRate)`

Returns the total price with tax applied. The tax rate defaults to 0.08 (8%).

### `createUserProfile(name, email, role)`

Creates a new user profile object with a generated UUID and slug.

### `processOrders(orders)`

Accepts an array of order objects and returns a summary including total
revenue, average order value, and the largest single order.

### `formatDate(date)`

Formats a JavaScript Date object into a `YYYY-MM-DD` string.

### `slugify(text)`

Converts an arbitrary string into a URL-friendly slug.

## Configuration

See `config/settings.json` for all available configuration options. The
required keys are:

- `apiUrl` — The base URL for the API
- `timeout` — Request timeout in milliseconds
- `retryCount` — Number of retry attempts on failure

## Troubleshooting

If you see `Missing config keys` errors, make sure your configuration file
includes all required fields listed above.

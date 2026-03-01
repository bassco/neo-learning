// app.js — Main application module
// UNIQUE_ID_APP — searchable marker for telescope grep exercises
// TELESCOPE_MARKER_ALPHA — unique marker for Exercise 3

import { formatDate, slugify, deepClone } from "./utils.js";

const APP_VERSION = "2.4.1";
const APP_NAME = "telescope-practice";

/**
 * Calculate the total price including tax.
 * @param {number} price - Base price
 * @param {number} taxRate - Tax rate as a decimal (e.g. 0.08)
 * @returns {number}
 */
export function calculateTotal(price, taxRate = 0.08) {
  if (price < 0) throw new Error("Price cannot be negative");
  return Math.round(price * (1 + taxRate) * 100) / 100;
}

/**
 * Build a user profile object.
 */
export function createUserProfile(name, email, role = "viewer") {
  return {
    id: crypto.randomUUID(),
    name,
    email,
    role,
    createdAt: formatDate(new Date()),
    slug: slugify(name),
  };
}

/**
 * Process a batch of orders and return a summary.
 */
export function processOrders(orders) {
  const summary = {
    totalOrders: orders.length,
    totalRevenue: 0,
    averageOrderValue: 0,
    largestOrder: null,
  };

  for (const order of orders) {
    const orderTotal = calculateTotal(order.price, order.taxRate);
    summary.totalRevenue += orderTotal;

    if (!summary.largestOrder || orderTotal > summary.largestOrder.total) {
      summary.largestOrder = { id: order.id, total: orderTotal };
    }
  }

  summary.averageOrderValue =
    orders.length > 0 ? summary.totalRevenue / orders.length : 0;

  return summary;
}

/**
 * Validate application configuration.
 */
export function validateConfig(config) {
  const required = ["apiUrl", "timeout", "retryCount"];
  const missing = required.filter((key) => !(key in config));

  if (missing.length > 0) {
    throw new Error(`Missing config keys: ${missing.join(", ")}`);
  }

  if (config.timeout < 1000) {
    console.warn("Timeout below 1000ms is not recommended");
  }

  return true;
}

/**
 * Application entry point.
 */
export function initApp(config) {
  validateConfig(config);

  console.log(`Starting ${APP_NAME} v${APP_VERSION}`);
  console.log(`API endpoint: ${config.apiUrl}`);

  return {
    version: APP_VERSION,
    name: APP_NAME,
    config: deepClone(config),
    started: new Date().toISOString(),
  };
}

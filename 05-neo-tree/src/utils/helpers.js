/**
 * General-purpose helper functions.
 */

/**
 * Capitalize the first letter of a string.
 * @param {string} str
 * @returns {string}
 */
export function capitalize(str) {
  if (!str) return "";
  return str.charAt(0).toUpperCase() + str.slice(1);
}

/**
 * Generate a random integer between min (inclusive) and max (exclusive).
 * @param {number} min
 * @param {number} max
 * @returns {number}
 */
export function randomInt(min, max) {
  return Math.floor(Math.random() * (max - min)) + min;
}

/**
 * Flatten a nested array to a given depth.
 * @param {Array} arr
 * @param {number} depth
 * @returns {Array}
 */
export function flatten(arr, depth = Infinity) {
  return arr.flat(depth);
}

/**
 * Group an array of objects by a key.
 * @param {Array} items
 * @param {string} key
 * @returns {Object}
 */
export function groupBy(items, key) {
  return items.reduce((groups, item) => {
    const value = item[key];
    (groups[value] = groups[value] || []).push(item);
    return groups;
  }, {});
}

/**
 * Remove duplicate values from an array.
 * @param {Array} arr
 * @returns {Array}
 */
export function unique(arr) {
  return [...new Set(arr)];
}

/**
 * Pick specific keys from an object.
 * @param {Object} obj
 * @param {string[]} keys
 * @returns {Object}
 */
export function pick(obj, keys) {
  return keys.reduce((result, key) => {
    if (key in obj) result[key] = obj[key];
    return result;
  }, {});
}

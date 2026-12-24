/**
 * Minimal JSON Schema (draft 2020-12 subset) validator. Zero dependencies.
 * Supports: type (incl. arrays, "integer", "null"), required, properties, additionalProperties,
 * items, minItems, maxItems, minProperties, minLength, maxLength, pattern, enum, const,
 * minimum, maximum, anyOf, oneOf, $ref ("#/$defs/name").
 * Returns an array of { path, message }.
 */
const typeOf = (v) => (v === null ? 'null' : Array.isArray(v) ? 'array' : Number.isInteger(v) ? 'integer' : typeof v);
const matchesType = (v, t) => { const a = typeOf(v); return t === a || (t === 'number' && a === 'integer'); };

export function validate(value, schema, root = schema, path = '$') {
  const errs = [];
  const err = (message) => errs.push({ path, message });
  if (schema === true || schema == null) return errs;
  if (schema === false) { err('not allowed'); return errs; }
  if (schema.$ref) {
    const name = schema.$ref.replace(/^#\/\$defs\//, '');
    return validate(value, root.$defs?.[name], root, path);
  }
  if (schema.anyOf) {
    const results = schema.anyOf.map(s => validate(value, s, root, path));
    if (!results.some(r => r.length === 0)) errs.push(...results.sort((a, b) => a.length - b.length)[0]);
    return errs;
  }
  if (schema.oneOf) {
    const ok = schema.oneOf.filter(s => validate(value, s, root, path).length === 0).length;
    if (ok !== 1) err(`must match exactly one schema in oneOf (matched ${ok})`);
  }
  if (schema.type) {
    const types = [].concat(schema.type);
    if (!types.some(t => matchesType(value, t))) { err(`expected ${types.join('|')}, got ${typeOf(value)}`); return errs; }
  }
  if ('const' in schema && JSON.stringify(value) !== JSON.stringify(schema.const)) err(`must equal ${JSON.stringify(schema.const)}`);
  if (schema.enum && !schema.enum.some(e => JSON.stringify(e) === JSON.stringify(value))) err(`must be one of ${schema.enum.join(', ')} (got ${JSON.stringify(value)})`);
  if (typeof value === 'string') {
    if (schema.minLength != null && value.length < schema.minLength) err(`too short (${value.length} < ${schema.minLength} chars)`);
    if (schema.maxLength != null && value.length > schema.maxLength) err(`too long (${value.length} > ${schema.maxLength} chars)`);
    if (schema.pattern && !new RegExp(schema.pattern, 'u').test(value)) err(`does not match ${schema.pattern}`);
  }
  if (typeof value === 'number') {
    if (schema.minimum != null && value < schema.minimum) err(`must be ≥ ${schema.minimum}`);
    if (schema.maximum != null && value > schema.maximum) err(`must be ≤ ${schema.maximum}`);
  }
  if (Array.isArray(value)) {
    if (schema.minItems != null && value.length < schema.minItems) err(`needs at least ${schema.minItems} items (has ${value.length})`);
    if (schema.maxItems != null && value.length > schema.maxItems) err(`allows at most ${schema.maxItems} items (has ${value.length})`);
    if (schema.items) value.forEach((v, i) => errs.push(...validate(v, schema.items, root, `${path}[${i}]`)));
  }
  if (typeOf(value) === 'object') {
    const keys = Object.keys(value);
    if (schema.minProperties != null && keys.length < schema.minProperties) err(`needs at least ${schema.minProperties} properties`);
    for (const r of schema.required || []) if (!(r in value)) errs.push({ path: `${path}.${r}`, message: 'is required' });
    for (const k of keys) {
      if (schema.properties && k in schema.properties) errs.push(...validate(value[k], schema.properties[k], root, `${path}.${k}`));
      else if (schema.additionalProperties !== undefined) errs.push(...validate(value[k], schema.additionalProperties, root, `${path}.${k}`));
    }
  }
  return errs;
}

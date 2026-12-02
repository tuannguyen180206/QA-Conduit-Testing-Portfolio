-- ============================================================================
-- Phase 3 (Day 10): SQL Data Integrity & Security Verification Queries
-- Target System: RealWorld (Conduit) Backend Database
-- Note: Adjust table/column names to match your local Conduit DB schema.
-- ============================================================================

-- 1. Verify article created via API is persisted with correct author mapping
SELECT
    a.id,
    a.slug,
    a.title,
    u.username AS author_username,
    a.created_at
FROM articles a
JOIN users u ON a.author_id = u.id
WHERE a.slug = 'api-test-article'
ORDER BY a.created_at DESC;

-- 2. Count total articles per author (verify no orphan records after DELETE)
SELECT
    u.username,
    COUNT(a.id) AS article_count
FROM users u
LEFT JOIN articles a ON a.author_id = u.id
GROUP BY u.username
ORDER BY article_count DESC;

-- 3. Security Check: Confirm no unsanitized XSS/SQLi payloads exist in users table
SELECT id, username, email, bio
FROM users
WHERE username LIKE '%<script>%'
   OR email LIKE '%'' OR ''1''=''1%'
   OR bio LIKE '%onerror=%';

-- 4. Security Check: Audit comments table for blank/whitespace-only records (Bug TC_INT_018)
SELECT id, article_id, author_id, body, created_at
FROM comments
WHERE TRIM(body) = '';

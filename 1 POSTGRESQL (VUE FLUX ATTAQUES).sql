/* =====================================================
    FLUX ATTAQUES MONDIALES
===================================================== */

CREATE OR REPLACE VIEW v_attack_map AS
SELECT
    ip,
    risk_score,
    created_at
FROM security_risk_log
WHERE risk_score >= 50
ORDER BY created_at DESC;

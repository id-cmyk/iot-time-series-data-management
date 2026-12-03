# Queries for Appliance Table

CREATE_APPLIANCE_QUERY = """
INSERT INTO appliances (name, houseid)
VALUES (%s, %s)
RETURNING applianceid,name,houseid;
"""

GET_APPLIANCE_BY_ID_QUERY = """
SELECT * FROM appliances WHERE applianceid = %s;
"""

DELETE_APPLIANCE_QUERY = """
DELETE FROM appliances 
WHERE applianceid = %s
RETURNING applianceid, name, houseid;
"""

RESET_SEQUENCE_QUERY = """
SELECT setval('appliances_applianceid_seq', (SELECT MAX(applianceid) FROM appliances));
"""

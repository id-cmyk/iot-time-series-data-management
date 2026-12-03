# Queries for House Table

CREATE_HOUSE_QUERY = """
INSERT INTO houses (addressline1, addressline2, city)
VALUES (%s, %s, %s)
RETURNING houseid, addressline1, addressline2, city;
"""

GET_HOUSE_BY_ID_QUERY = """
SELECT * FROM houses WHERE houseid = %s;
"""

DELETE_HOUSE_QUERY = """
DELETE FROM houses 
WHERE houseid = %s
RETURNING houseid, addressline1, addressline2, city;
"""

RESET_SEQUENCE_QUERY = """
SELECT setval('houses_houseid_seq', (SELECT MAX(houseid) FROM houses));
"""

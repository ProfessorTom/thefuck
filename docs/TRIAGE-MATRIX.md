# Triage Matrix v1.0 — 156 open PRs, all dispositioned

> Snapshot: upstream nvbn/thefuck, main @ c7e7e1d (last commit 2024-01-25; last PyPI release 2022-01).
> Every open PR is dispositioned below. Nothing lands without attribution (see ABSORPTION-LEDGER.md).

| Bucket | Count | PRs |
| --- | --- | --- |
| Python 3.12+ compatibility (mega-cluster) | 19 | #1180, #1247, #1359, #1404, #1465, #1475, #1479, #1483, #1487, #1497, #1499, #1516, #1525, #1534, #1555, #1569, #1580, #1610, #1619 |
| New correction rules | 39 | #734, #736, #883, #887, #948, #992, #1060, #1082, #1102, #1114, #1115, #1121, #1122, #1155, #1243, #1244, #1255, #1289, #1343, #1347, #1351, #1363, #1365, #1373, #1378, #1387, #1388, #1393, #1417, #1426, #1429, #1442, #1514, #1553, #1615, #1624, #1626, #1634, #1635 |
| Bug fixes & safety | 28 | #777, #804, #988, #1006, #1007, #1013, #1020, #1093, #1103, #1258, #1281, #1295, #1353, #1355, #1362, #1367, #1412, #1470, #1537, #1539, #1551, #1562, #1600, #1607, #1614, #1636, #1637, #1639 |
| Dependency modernization (one cluster, 27 near-duplicate bumps) | 27 | #1573, #1574, #1575, #1577, #1578, #1579, #1581, #1582, #1583, #1584, #1585, #1586, #1587, #1588, #1589, #1590, #1591, #1592, #1593, #1594, #1595, #1596, #1597, #1598, #1599, #1601, #1603 |
| Features & performance | 13 | #790, #1038, #1063, #1101, #1104, #1186, #1306, #1323, #1459, #1494, #1506, #1538, #1576 |
| Documentation | 13 | #1010, #1064, #1260, #1284, #1294, #1304, #1375, #1468, #1493, #1498, #1513, #1517, #1627 |
| Test/CI modernization | 10 | #1130, #1344, #1358, #1437, #1451, #1454, #1474, #1523, #1550, #1557 |
| Refactoring | 7 | #873, #964, #987, #995, #1297, #1311, #1331 |

## Priority order

1. **Python 3.12+ compatibility first** — the tool does not install on current Python (19 PRs fix the same class of breakage: `distutils` removal, `imp` removal, `pkg_resources`). One best implementation per fix, all authors credited.
2. **Safety fixes** — `rm /` guard (#988), self-protection (#1020), `dirty_unzip` cwd escape (#1639).
3. **Bug fixes** — 28 PRs, absorbed with attribution.
4. **New rules** — 39 PRs; same-topic duplicates (paru ×2, GPT rules ×2) deduped to one best implementation each.
5. The rest per bucket.

## Notes

- The dependency cluster (27 PRs, mostly from one author submitting near-identical `chore(deps)` bumps on consecutive days) is treated as **one** work item: pick the best complete implementation, credit the author.
- 24 PRs were filed in the six months before this snapshot — the community never left.

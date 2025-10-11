---
title: "Latest News"
type: landing
weight: 30

# Seksjonstype
widget: pages            # (HugoBlox v5: lister innhold)
design:
  view: list             # eller: card
  columns: 1

# Hvilke sider skal vises
content:
  page_type: post        # viser innhold i content/post/ (eller news)
  count: 6
  sort_by: date
  order: desc
  filter:
    exclude_featured: false
    exclude_past: false
    exclude_future: false
---


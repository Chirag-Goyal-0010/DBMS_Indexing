# DBMS Indexing Examples

This project demonstrates **major indexing structures** taught in DBMS courses.  
Each index type is implemented in **Python** with a minimal working demo (insert/search/query).  

## 📂 Structure
- **ordered_indices/**
  - `clustering_dense.py` – Dense index (every record indexed)
  - `clustering_sparse.py` – Sparse index (block-level entries)
- **b_plus_tree/**
  - `bplustree.py` – Simplified B+ Tree
- **hash_index/**
  - `static_hash.py` – Static hashing (separate chaining)
  - `dynamic_hash.py` – Extendible hashing demo
- **bitmap_index/**
  - `bitmap_index.py` – Bitmap index for categorical data
- **multikey_index/**
  - `composite_index.py` – Composite (multi-key) index
- **write_optimized/**
  - `lsm_tree.py` – Log-structured merge tree
- **spatial_index/**
  - `kdtree.py` – KD-Tree
  - `quadtree.py` – Quadtree
  - `rtree.py` – R-Tree (simplified)

## 🚀 Running
From project root, run any example:
```bash
python ordered_indices/clustering_dense.py
python b_plus_tree/bplustree.py

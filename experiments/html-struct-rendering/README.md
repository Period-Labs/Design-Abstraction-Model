# HTML Struct Rendering

Status: Reference Experiment  
Date: 2026-08-17

## Purpose

Struct Core採用後、HTML/UIを最優先の実用対象として、Design Model上のCard StructをHTMLへ投影できるか確認する。

## Input

`model.json`

Card Struct:

- image
- title
- meta

Preserved Relations:

- common-parent
- member-order
- member-style
- content-role-binding

## Expected Result

RendererはStructを単なる文字列テンプレートとして展開するのではなく、model上のnode hierarchy / order / role / styleを保持したHTMLを生成する。

HTML上には `data-dam-id` と `data-role` を残し、生成後もDAM Objectとの対応を追跡できるようにする。

## Current Scope

v0.1では静的HTMLのみ。

まだ以下は対象外。

- responsive constraint solving
- CSS class extraction / tokenization
- semantic HTML critic
- accessibility critic
- browser-derived layout evidence
- DOMからDAMへのround-trip

これらはHTML/UI優先の次段階で追加する。

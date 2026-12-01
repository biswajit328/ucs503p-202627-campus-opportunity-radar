# Nexora opportunity data quality audit

- Read-only snapshot: 625 opportunities. No rows were modified.
- Exact duplicate fingerprint: normalized title, organization, description, application URL, and deadline date.
- URL groups are normalized by scheme/host case and trailing slash; generic portals may be shared by unrelated records.

## Duplicate counts

- Exact content and URL: 88 groups; 558 rows; 470 excess rows.
- Title and organization: 21 groups; 602 rows; 581 excess rows.
- Application URL: 3 groups; 566 rows; 563 excess rows.

## Exact duplicate groups (IDs)

- `AI/ML Campus Hackathon` / `CSE Department` — 10 (B0/A0/S0), 25 (B0/A0/S0), 40 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 11 (B0/A0/S0), 26 (B0/A0/S0), 41 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 12 (B0/A0/S0), 27 (B0/A0/S0), 42 (B0/A0/S0)
- `After Update` / `CSE Department` — 13 (B0/A0/S0), 28 (B0/A0/S0), 43 (B0/A0/S0)
- `Locked` / `CSE Department` — 14 (B0/A0/S0), 29 (B0/A0/S0), 44 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 16 (B0/A0/S0), 31 (B0/A0/S0), 46 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 17 (B0/A0/S0), 32 (B0/A0/S0), 47 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 18 (B0/A0/S0), 33 (B0/A0/S0), 48 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 19 (B0/A0/S0), 34 (B0/A0/S0), 49 (B0/A0/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 20 (B0/A0/S0), 35 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 21 (B1/A0/S0), 36 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 22 (B1/A0/S0), 37 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 23 (B0/A0/S0), 38 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 24 (B0/A0/S0), 39 (B0/A0/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 50 (B0/A0/S0), 65 (B0/A0/S0), 80 (B0/A0/S0), 95 (B0/A0/S0), 110 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 51 (B1/A0/S0), 66 (B1/A0/S0), 81 (B1/A0/S0), 96 (B1/A0/S0), 111 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 52 (B1/A0/S0), 67 (B1/A0/S0), 82 (B1/A0/S0), 97 (B1/A0/S0), 112 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 53 (B0/A0/S0), 68 (B0/A0/S0), 83 (B0/A0/S0), 98 (B0/A0/S0), 113 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 54 (B0/A0/S0), 69 (B0/A0/S0), 84 (B0/A0/S0), 99 (B0/A0/S0), 114 (B0/A0/S0)
- `AI/ML Campus Hackathon` / `CSE Department` — 55 (B0/A0/S0), 70 (B0/A0/S0), 85 (B0/A0/S0), 100 (B0/A0/S0), 115 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 56 (B0/A0/S0), 71 (B0/A0/S0), 86 (B0/A0/S0), 101 (B0/A0/S0), 116 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 57 (B0/A0/S0), 72 (B0/A0/S0), 87 (B0/A0/S0), 102 (B0/A0/S0), 117 (B0/A0/S0)
- `After Update` / `CSE Department` — 58 (B0/A0/S0), 73 (B0/A0/S0), 88 (B0/A0/S0), 103 (B0/A0/S0), 118 (B0/A0/S0)
- `Locked` / `CSE Department` — 59 (B0/A0/S0), 74 (B0/A0/S0), 89 (B0/A0/S0), 104 (B0/A0/S0), 119 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 61 (B0/A0/S0), 76 (B0/A0/S0), 91 (B0/A0/S0), 106 (B0/A0/S0), 121 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 62 (B0/A0/S0), 77 (B0/A0/S0), 92 (B0/A0/S0), 107 (B0/A0/S0), 122 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 63 (B0/A0/S0), 78 (B0/A0/S0), 93 (B0/A0/S0), 108 (B0/A0/S0), 123 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 64 (B0/A0/S0), 79 (B0/A0/S0), 94 (B0/A0/S0), 109 (B0/A0/S0), 124 (B0/A0/S0)
- `Trackable Opportunity` / `CSE Department` — 125 (B0/A0/S0), 145 (B0/A0/S0)
- `Default Status Test` / `CSE Department` — 126 (B0/A1/S0), 146 (B0/A1/S0)
- `List Applications Test` / `CSE Department` — 127 (B0/A1/S0), 147 (B0/A1/S0)
- `Update Status Test` / `CSE Department` — 128 (B0/A1/S0), 148 (B0/A1/S0)
- `Ownership Test` / `CSE Department` — 129 (B0/A1/S0), 149 (B0/A1/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 130 (B0/A0/S0), 150 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 131 (B1/A0/S0), 151 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 132 (B1/A0/S0), 152 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 133 (B0/A0/S0), 153 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 134 (B0/A0/S0), 154 (B0/A0/S0)
- `AI/ML Campus Hackathon` / `CSE Department` — 135 (B0/A0/S0), 155 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 136 (B0/A0/S0), 156 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 137 (B0/A0/S0), 157 (B0/A0/S0)
- `After Update` / `CSE Department` — 138 (B0/A0/S0), 158 (B0/A0/S0)
- `Locked` / `CSE Department` — 139 (B0/A0/S0), 159 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 141 (B0/A0/S0), 161 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 142 (B0/A0/S0), 162 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 143 (B0/A0/S0), 163 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 144 (B0/A0/S0), 164 (B0/A0/S0)
- `Campus Coding Contest` / `Coding Club` — 165 (B1/A0/S1), 195 (B0/A0/S1), 217 (B0/A0/S1), 242 (B0/A0/S1), 265 (B0/A0/S1), 289 (B0/A0/S1), 312 (B0/A0/S1), 335 (B0/A0/S1), 357 (B0/A0/S1), 379 (B0/A0/S1), 401 (B0/A0/S1), 423 (B0/A0/S1), 445 (B0/A0/S1), 467 (B0/A0/S1), 489 (B0/A0/S1), 511 (B0/A0/S1), 533 (B0/A0/S1), 555 (B0/A0/S1), 577 (B0/A0/S1), 599 (B0/A0/S1), 631 (B0/A0/S1), 653 (B0/A0/S1)
- `Campus Coding Contest` / `Coding Club` — 166 (B1/A0/S1), 196 (B0/A0/S1), 218 (B0/A0/S1), 243 (B0/A0/S1), 266 (B0/A0/S1), 290 (B0/A0/S1), 313 (B0/A0/S1), 336 (B0/A0/S1), 358 (B0/A0/S1), 380 (B0/A0/S1), 402 (B0/A0/S1), 424 (B0/A0/S1), 446 (B0/A0/S1), 468 (B0/A0/S1), 490 (B0/A0/S1), 512 (B0/A0/S1), 534 (B0/A0/S1), 556 (B0/A0/S1), 578 (B0/A0/S1), 600 (B0/A0/S1), 632 (B0/A0/S1), 654 (B0/A0/S1)
- `Trackable Opportunity` / `CSE Department` — 175 (B0/A0/S0), 197 (B0/A0/S0), 222 (B0/A0/S0), 244 (B0/A0/S0), 268 (B0/A0/S0), 291 (B0/A0/S0), 315 (B0/A0/S0), 337 (B0/A0/S0), 359 (B0/A0/S0), 381 (B0/A0/S0)
- `Default Status Test` / `CSE Department` — 176 (B0/A1/S0), 198 (B0/A1/S0), 223 (B0/A1/S0), 245 (B0/A1/S0), 269 (B0/A1/S0), 292 (B0/A1/S0), 316 (B0/A1/S0), 338 (B0/A1/S0), 360 (B0/A1/S0), 382 (B0/A1/S0)
- `List Applications Test` / `CSE Department` — 177 (B0/A1/S0), 199 (B0/A1/S0), 224 (B0/A1/S0), 246 (B0/A1/S0), 270 (B0/A1/S0), 293 (B0/A1/S0), 317 (B0/A1/S0), 339 (B0/A1/S0), 361 (B0/A1/S0), 383 (B0/A1/S0)
- `Update Status Test` / `CSE Department` — 178 (B0/A1/S0), 200 (B0/A1/S0), 225 (B0/A1/S0), 247 (B0/A1/S0), 271 (B0/A1/S0), 294 (B0/A1/S0), 318 (B0/A1/S0), 340 (B0/A1/S0), 362 (B0/A1/S0), 384 (B0/A1/S0)
- `Ownership Test` / `CSE Department` — 179 (B0/A1/S0), 201 (B0/A1/S0), 226 (B0/A1/S0), 248 (B0/A1/S0), 272 (B0/A1/S0), 295 (B0/A1/S0), 319 (B0/A1/S0), 341 (B0/A1/S0), 363 (B0/A1/S0), 385 (B0/A1/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 180 (B0/A0/S0), 202 (B0/A0/S0), 227 (B0/A0/S0), 249 (B0/A0/S0), 273 (B0/A0/S0), 296 (B0/A0/S0), 320 (B0/A0/S0), 342 (B0/A0/S0), 364 (B0/A0/S0), 386 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 181 (B1/A0/S0), 203 (B1/A0/S0), 228 (B1/A0/S0), 250 (B1/A0/S0), 274 (B1/A0/S0), 297 (B1/A0/S0), 321 (B1/A0/S0), 343 (B1/A0/S0), 365 (B1/A0/S0), 387 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 182 (B1/A0/S0), 204 (B1/A0/S0), 229 (B1/A0/S0), 251 (B1/A0/S0), 275 (B1/A0/S0), 298 (B1/A0/S0), 322 (B1/A0/S0), 344 (B1/A0/S0), 366 (B1/A0/S0), 388 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 183 (B0/A0/S0), 205 (B0/A0/S0), 230 (B0/A0/S0), 252 (B0/A0/S0), 277 (B0/A0/S0), 299 (B0/A0/S0), 323 (B0/A0/S0), 345 (B0/A0/S0), 367 (B0/A0/S0), 389 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 184 (B0/A0/S0), 206 (B0/A0/S0), 231 (B0/A0/S0), 253 (B0/A0/S0), 278 (B0/A0/S0), 300 (B0/A0/S0), 324 (B0/A0/S0), 346 (B0/A0/S0), 368 (B0/A0/S0), 390 (B0/A0/S0)
- `AI/ML Campus Hackathon` / `CSE Department` — 185 (B0/A0/S0), 207 (B0/A0/S0), 232 (B0/A0/S0), 254 (B0/A0/S0), 279 (B0/A0/S0), 301 (B0/A0/S0), 325 (B0/A0/S0), 347 (B0/A0/S0), 369 (B0/A0/S0), 391 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 186 (B0/A0/S0), 208 (B0/A0/S0), 233 (B0/A0/S0), 255 (B0/A0/S0), 280 (B0/A0/S0), 302 (B0/A0/S0), 326 (B0/A0/S0), 348 (B0/A0/S0), 370 (B0/A0/S0), 392 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 187 (B0/A0/S0), 209 (B0/A0/S0), 234 (B0/A0/S0), 256 (B0/A0/S0), 281 (B0/A0/S0), 303 (B0/A0/S0), 327 (B0/A0/S0), 349 (B0/A0/S0), 371 (B0/A0/S0), 393 (B0/A0/S0)
- `After Update` / `CSE Department` — 188 (B0/A0/S0), 210 (B0/A0/S0), 235 (B0/A0/S0), 257 (B0/A0/S0), 282 (B0/A0/S0), 304 (B0/A0/S0), 328 (B0/A0/S0), 350 (B0/A0/S0), 372 (B0/A0/S0), 394 (B0/A0/S0)
- `Locked` / `CSE Department` — 189 (B0/A0/S0), 211 (B0/A0/S0), 236 (B0/A0/S0), 258 (B0/A0/S0), 283 (B0/A0/S0), 305 (B0/A0/S0), 329 (B0/A0/S0), 351 (B0/A0/S0), 373 (B0/A0/S0), 395 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 191 (B0/A0/S0), 213 (B0/A0/S0), 238 (B0/A0/S0), 260 (B0/A0/S0), 285 (B0/A0/S0), 308 (B0/A0/S0), 331 (B0/A0/S0), 353 (B0/A0/S0), 375 (B0/A0/S0), 397 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 192 (B0/A0/S0), 214 (B0/A0/S0), 239 (B0/A0/S0), 261 (B0/A0/S0), 286 (B0/A0/S0), 309 (B0/A0/S0), 332 (B0/A0/S0), 354 (B0/A0/S0), 376 (B0/A0/S0), 398 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 193 (B0/A0/S0), 215 (B0/A0/S0), 240 (B0/A0/S0), 262 (B0/A0/S0), 287 (B0/A0/S0), 310 (B0/A0/S0), 333 (B0/A0/S0), 355 (B0/A0/S0), 377 (B0/A0/S0), 399 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 194 (B0/A0/S0), 216 (B0/A0/S0), 241 (B0/A0/S0), 263 (B0/A0/S0), 288 (B0/A0/S0), 311 (B0/A0/S0), 334 (B0/A0/S0), 356 (B0/A0/S0), 378 (B0/A0/S0), 400 (B0/A0/S0)
- `React and Python Internship 4` / `Phase 8 Org` — 219 (B0/A4/S0), 220 (B0/A0/S0), 221 (B0/A0/S0), 264 (B0/A0/S0), 267 (B0/A0/S0), 276 (B0/A0/S0), 306 (B0/A0/S0), 314 (B0/A0/S0)
- `Trackable Opportunity` / `CSE Department` — 403 (B0/A0/S0), 425 (B0/A0/S0), 447 (B0/A0/S0), 469 (B0/A0/S0), 491 (B0/A0/S0), 513 (B0/A0/S0), 535 (B0/A0/S0), 557 (B0/A0/S0), 579 (B0/A0/S0)
- `Default Status Test` / `CSE Department` — 404 (B0/A1/S0), 426 (B0/A1/S0), 448 (B0/A1/S0), 470 (B0/A1/S0), 492 (B0/A1/S0), 514 (B0/A1/S0), 536 (B0/A1/S0), 558 (B0/A1/S0), 580 (B0/A1/S0)
- `List Applications Test` / `CSE Department` — 405 (B0/A1/S0), 427 (B0/A1/S0), 449 (B0/A1/S0), 471 (B0/A1/S0), 493 (B0/A1/S0), 515 (B0/A1/S0), 537 (B0/A1/S0), 559 (B0/A1/S0), 581 (B0/A1/S0)
- `Update Status Test` / `CSE Department` — 406 (B0/A1/S0), 428 (B0/A1/S0), 450 (B0/A1/S0), 472 (B0/A1/S0), 494 (B0/A1/S0), 516 (B0/A1/S0), 538 (B0/A1/S0), 560 (B0/A1/S0), 582 (B0/A1/S0)
- `Ownership Test` / `CSE Department` — 407 (B0/A1/S0), 429 (B0/A1/S0), 451 (B0/A1/S0), 473 (B0/A1/S0), 495 (B0/A1/S0), 517 (B0/A1/S0), 539 (B0/A1/S0), 561 (B0/A1/S0), 583 (B0/A1/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 408 (B0/A0/S0), 430 (B0/A0/S0), 452 (B0/A0/S0), 474 (B0/A0/S0), 496 (B0/A0/S0), 518 (B0/A0/S0), 540 (B0/A0/S0), 562 (B0/A0/S0), 584 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 409 (B1/A0/S0), 431 (B1/A0/S0), 453 (B1/A0/S0), 475 (B1/A0/S0), 497 (B1/A0/S0), 519 (B1/A0/S0), 541 (B1/A0/S0), 563 (B1/A0/S0), 585 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 410 (B1/A0/S0), 432 (B1/A0/S0), 454 (B1/A0/S0), 476 (B1/A0/S0), 498 (B1/A0/S0), 520 (B1/A0/S0), 542 (B1/A0/S0), 564 (B1/A0/S0), 586 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 411 (B0/A0/S0), 433 (B0/A0/S0), 455 (B0/A0/S0), 477 (B0/A0/S0), 499 (B0/A0/S0), 521 (B0/A0/S0), 543 (B0/A0/S0), 565 (B0/A0/S0), 587 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 412 (B0/A0/S0), 434 (B0/A0/S0), 456 (B0/A0/S0), 478 (B0/A0/S0), 500 (B0/A0/S0), 522 (B0/A0/S0), 544 (B0/A0/S0), 566 (B0/A0/S0), 588 (B0/A0/S0)
- `AI/ML Campus Hackathon` / `CSE Department` — 413 (B0/A0/S0), 435 (B0/A0/S0), 457 (B0/A0/S0), 479 (B0/A0/S0), 501 (B0/A0/S0), 523 (B0/A0/S0), 545 (B0/A0/S0), 567 (B0/A0/S0), 589 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 414 (B0/A0/S0), 436 (B0/A0/S0), 458 (B0/A0/S0), 480 (B0/A0/S0), 502 (B0/A0/S0), 524 (B0/A0/S0), 546 (B0/A0/S0), 568 (B0/A0/S0), 590 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 415 (B0/A0/S0), 437 (B0/A0/S0), 459 (B0/A0/S0), 481 (B0/A0/S0), 503 (B0/A0/S0), 525 (B0/A0/S0), 547 (B0/A0/S0), 569 (B0/A0/S0), 591 (B0/A0/S0)
- `After Update` / `CSE Department` — 416 (B0/A0/S0), 438 (B0/A0/S0), 460 (B0/A0/S0), 482 (B0/A0/S0), 504 (B0/A0/S0), 526 (B0/A0/S0), 548 (B0/A0/S0), 570 (B0/A0/S0), 592 (B0/A0/S0)
- `Locked` / `CSE Department` — 417 (B0/A0/S0), 439 (B0/A0/S0), 461 (B0/A0/S0), 483 (B0/A0/S0), 505 (B0/A0/S0), 527 (B0/A0/S0), 549 (B0/A0/S0), 571 (B0/A0/S0), 593 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 419 (B0/A0/S0), 441 (B0/A0/S0), 463 (B0/A0/S0), 485 (B0/A0/S0), 507 (B0/A0/S0), 529 (B0/A0/S0), 551 (B0/A0/S0), 573 (B0/A0/S0), 595 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 420 (B0/A0/S0), 442 (B0/A0/S0), 464 (B0/A0/S0), 486 (B0/A0/S0), 508 (B0/A0/S0), 530 (B0/A0/S0), 552 (B0/A0/S0), 574 (B0/A0/S0), 596 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 421 (B0/A0/S0), 443 (B0/A0/S0), 465 (B0/A0/S0), 487 (B0/A0/S0), 509 (B0/A0/S0), 531 (B0/A0/S0), 553 (B0/A0/S0), 575 (B0/A0/S0), 597 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 422 (B0/A0/S0), 444 (B0/A0/S0), 466 (B0/A0/S0), 488 (B0/A0/S0), 510 (B0/A0/S0), 532 (B0/A0/S0), 554 (B0/A0/S0), 576 (B0/A0/S0), 598 (B0/A0/S0)

## Same title and organization groups (IDs)

- `AI/ML Campus Hackathon` / `CSE Department` — 1 (B0/A0/S0), 2 (B4/A2/S0), 10 (B0/A0/S0), 25 (B0/A0/S0), 40 (B0/A0/S0), 55 (B0/A0/S0), 70 (B0/A0/S0), 85 (B0/A0/S0), 100 (B0/A0/S0), 115 (B0/A0/S0), 135 (B0/A0/S0), 155 (B0/A0/S0), 185 (B0/A0/S0), 207 (B0/A0/S0), 232 (B0/A0/S0), 254 (B0/A0/S0), 279 (B0/A0/S0), 301 (B0/A0/S0), 325 (B0/A0/S0), 347 (B0/A0/S0), 369 (B0/A0/S0), 391 (B0/A0/S0), 413 (B0/A0/S0), 435 (B0/A0/S0), 457 (B0/A0/S0), 479 (B0/A0/S0), 501 (B0/A0/S0), 523 (B0/A0/S0), 545 (B0/A0/S0), 567 (B0/A0/S0), 589 (B0/A0/S0), 621 (B0/A0/S0), 643 (B0/A0/S0)
- `Unique Listing Test` / `CSE Department` — 3 (B1/A0/S0), 11 (B0/A0/S0), 26 (B0/A0/S0), 41 (B0/A0/S0), 56 (B0/A0/S0), 71 (B0/A0/S0), 86 (B0/A0/S0), 101 (B0/A0/S0), 116 (B0/A0/S0), 136 (B0/A0/S0), 156 (B0/A0/S0), 186 (B0/A0/S0), 208 (B0/A0/S0), 233 (B0/A0/S0), 255 (B0/A0/S0), 280 (B0/A0/S0), 302 (B0/A0/S0), 326 (B0/A0/S0), 348 (B0/A0/S0), 370 (B0/A0/S0), 392 (B0/A0/S0), 414 (B0/A0/S0), 436 (B0/A0/S0), 458 (B0/A0/S0), 480 (B0/A0/S0), 502 (B0/A0/S0), 524 (B0/A0/S0), 546 (B0/A0/S0), 568 (B0/A0/S0), 590 (B0/A0/S0), 622 (B0/A0/S0), 644 (B0/A0/S0)
- `Fetch Me` / `CSE Department` — 4 (B0/A0/S0), 12 (B0/A0/S0), 27 (B0/A0/S0), 42 (B0/A0/S0), 57 (B0/A0/S0), 72 (B0/A0/S0), 87 (B0/A0/S0), 102 (B0/A0/S0), 117 (B0/A0/S0), 137 (B0/A0/S0), 157 (B0/A0/S0), 187 (B0/A0/S0), 209 (B0/A0/S0), 234 (B0/A0/S0), 256 (B0/A0/S0), 281 (B0/A0/S0), 303 (B0/A0/S0), 327 (B0/A0/S0), 349 (B0/A0/S0), 371 (B0/A0/S0), 393 (B0/A0/S0), 415 (B0/A0/S0), 437 (B0/A0/S0), 459 (B0/A0/S0), 481 (B0/A0/S0), 503 (B0/A0/S0), 525 (B0/A0/S0), 547 (B0/A0/S0), 569 (B0/A0/S0), 591 (B0/A0/S0), 623 (B0/A0/S0), 645 (B0/A0/S0)
- `After Update` / `CSE Department` — 5 (B0/A0/S0), 13 (B0/A0/S0), 28 (B0/A0/S0), 43 (B0/A0/S0), 58 (B0/A0/S0), 73 (B0/A0/S0), 88 (B0/A0/S0), 103 (B0/A0/S0), 118 (B0/A0/S0), 138 (B0/A0/S0), 158 (B0/A0/S0), 188 (B0/A0/S0), 210 (B0/A0/S0), 235 (B0/A0/S0), 257 (B0/A0/S0), 282 (B0/A0/S0), 304 (B0/A0/S0), 328 (B0/A0/S0), 350 (B0/A0/S0), 372 (B0/A0/S0), 394 (B0/A0/S0), 416 (B0/A0/S0), 438 (B0/A0/S0), 460 (B0/A0/S0), 482 (B0/A0/S0), 504 (B0/A0/S0), 526 (B0/A0/S0), 548 (B0/A0/S0), 570 (B0/A0/S0), 592 (B0/A0/S0), 624 (B0/A0/S0), 646 (B0/A0/S0)
- `Locked` / `CSE Department` — 6 (B0/A0/S0), 14 (B0/A0/S0), 29 (B0/A0/S0), 44 (B0/A0/S0), 59 (B0/A0/S0), 74 (B0/A0/S0), 89 (B0/A0/S0), 104 (B0/A0/S0), 119 (B0/A0/S0), 139 (B0/A0/S0), 159 (B0/A0/S0), 189 (B0/A0/S0), 211 (B0/A0/S0), 236 (B0/A0/S0), 258 (B0/A0/S0), 283 (B0/A0/S0), 305 (B0/A0/S0), 329 (B0/A0/S0), 351 (B0/A0/S0), 373 (B0/A0/S0), 395 (B0/A0/S0), 417 (B0/A0/S0), 439 (B0/A0/S0), 461 (B0/A0/S0), 483 (B0/A0/S0), 505 (B0/A0/S0), 527 (B0/A0/S0), 549 (B0/A0/S0), 571 (B0/A0/S0), 593 (B0/A0/S0), 625 (B0/A0/S0), 647 (B0/A0/S0)
- `Keyword Match Hackathon` / `CSE Department` — 16 (B0/A0/S0), 31 (B0/A0/S0), 46 (B0/A0/S0), 61 (B0/A0/S0), 76 (B0/A0/S0), 91 (B0/A0/S0), 106 (B0/A0/S0), 121 (B0/A0/S0), 141 (B0/A0/S0), 161 (B0/A0/S0), 191 (B0/A0/S0), 213 (B0/A0/S0), 238 (B0/A0/S0), 260 (B0/A0/S0), 285 (B0/A0/S0), 308 (B0/A0/S0), 331 (B0/A0/S0), 353 (B0/A0/S0), 375 (B0/A0/S0), 397 (B0/A0/S0), 419 (B0/A0/S0), 441 (B0/A0/S0), 463 (B0/A0/S0), 485 (B0/A0/S0), 507 (B0/A0/S0), 529 (B0/A0/S0), 551 (B0/A0/S0), 573 (B0/A0/S0), 595 (B0/A0/S0), 627 (B0/A0/S0), 649 (B0/A0/S0)
- `Skill Filter Test` / `CSE Department` — 17 (B0/A0/S0), 32 (B0/A0/S0), 47 (B0/A0/S0), 62 (B0/A0/S0), 77 (B0/A0/S0), 92 (B0/A0/S0), 107 (B0/A0/S0), 122 (B0/A0/S0), 142 (B0/A0/S0), 162 (B0/A0/S0), 192 (B0/A0/S0), 214 (B0/A0/S0), 239 (B0/A0/S0), 261 (B0/A0/S0), 286 (B0/A0/S0), 309 (B0/A0/S0), 332 (B0/A0/S0), 354 (B0/A0/S0), 376 (B0/A0/S0), 398 (B0/A0/S0), 420 (B0/A0/S0), 442 (B0/A0/S0), 464 (B0/A0/S0), 486 (B0/A0/S0), 508 (B0/A0/S0), 530 (B0/A0/S0), 552 (B0/A0/S0), 574 (B0/A0/S0), 596 (B0/A0/S0), 628 (B0/A0/S0), 650 (B0/A0/S0)
- `Mechanical Only` / `CSE Department` — 18 (B0/A0/S0), 33 (B0/A0/S0), 48 (B0/A0/S0), 63 (B0/A0/S0), 78 (B0/A0/S0), 93 (B0/A0/S0), 108 (B0/A0/S0), 123 (B0/A0/S0), 143 (B0/A0/S0), 163 (B0/A0/S0), 193 (B0/A0/S0), 215 (B0/A0/S0), 240 (B0/A0/S0), 262 (B0/A0/S0), 287 (B0/A0/S0), 310 (B0/A0/S0), 333 (B0/A0/S0), 355 (B0/A0/S0), 377 (B0/A0/S0), 399 (B0/A0/S0), 421 (B0/A0/S0), 443 (B0/A0/S0), 465 (B0/A0/S0), 487 (B0/A0/S0), 509 (B0/A0/S0), 531 (B0/A0/S0), 553 (B0/A0/S0), 575 (B0/A0/S0), 597 (B0/A0/S0), 629 (B0/A0/S0), 651 (B0/A0/S0)
- `Combo Filter Test` / `CSE Department` — 19 (B0/A0/S0), 34 (B0/A0/S0), 49 (B0/A0/S0), 64 (B0/A0/S0), 79 (B0/A0/S0), 94 (B0/A0/S0), 109 (B0/A0/S0), 124 (B0/A0/S0), 144 (B0/A0/S0), 164 (B0/A0/S0), 194 (B0/A0/S0), 216 (B0/A0/S0), 241 (B0/A0/S0), 263 (B0/A0/S0), 288 (B0/A0/S0), 311 (B0/A0/S0), 334 (B0/A0/S0), 356 (B0/A0/S0), 378 (B0/A0/S0), 400 (B0/A0/S0), 422 (B0/A0/S0), 444 (B0/A0/S0), 466 (B0/A0/S0), 488 (B0/A0/S0), 510 (B0/A0/S0), 532 (B0/A0/S0), 554 (B0/A0/S0), 576 (B0/A0/S0), 598 (B0/A0/S0), 630 (B0/A0/S0), 652 (B0/A0/S0)
- `Bookmarkable Opportunity` / `CSE Department` — 20 (B0/A0/S0), 35 (B0/A0/S0), 50 (B0/A0/S0), 65 (B0/A0/S0), 80 (B0/A0/S0), 95 (B0/A0/S0), 110 (B0/A0/S0), 130 (B0/A0/S0), 150 (B0/A0/S0), 180 (B0/A0/S0), 202 (B0/A0/S0), 227 (B0/A0/S0), 249 (B0/A0/S0), 273 (B0/A0/S0), 296 (B0/A0/S0), 320 (B0/A0/S0), 342 (B0/A0/S0), 364 (B0/A0/S0), 386 (B0/A0/S0), 408 (B0/A0/S0), 430 (B0/A0/S0), 452 (B0/A0/S0), 474 (B0/A0/S0), 496 (B0/A0/S0), 518 (B0/A0/S0), 540 (B0/A0/S0), 562 (B0/A0/S0), 584 (B0/A0/S0), 616 (B0/A0/S0), 638 (B0/A0/S0)
- `List Test Opportunity` / `CSE Department` — 21 (B1/A0/S0), 36 (B1/A0/S0), 51 (B1/A0/S0), 66 (B1/A0/S0), 81 (B1/A0/S0), 96 (B1/A0/S0), 111 (B1/A0/S0), 131 (B1/A0/S0), 151 (B1/A0/S0), 181 (B1/A0/S0), 203 (B1/A0/S0), 228 (B1/A0/S0), 250 (B1/A0/S0), 274 (B1/A0/S0), 297 (B1/A0/S0), 321 (B1/A0/S0), 343 (B1/A0/S0), 365 (B1/A0/S0), 387 (B1/A0/S0), 409 (B1/A0/S0), 431 (B1/A0/S0), 453 (B1/A0/S0), 475 (B1/A0/S0), 497 (B1/A0/S0), 519 (B1/A0/S0), 541 (B1/A0/S0), 563 (B1/A0/S0), 585 (B1/A0/S0), 617 (B1/A0/S0), 639 (B1/A0/S0)
- `Duplicate Test Opportunity` / `CSE Department` — 22 (B1/A0/S0), 37 (B1/A0/S0), 52 (B1/A0/S0), 67 (B1/A0/S0), 82 (B1/A0/S0), 97 (B1/A0/S0), 112 (B1/A0/S0), 132 (B1/A0/S0), 152 (B1/A0/S0), 182 (B1/A0/S0), 204 (B1/A0/S0), 229 (B1/A0/S0), 251 (B1/A0/S0), 275 (B1/A0/S0), 298 (B1/A0/S0), 322 (B1/A0/S0), 344 (B1/A0/S0), 366 (B1/A0/S0), 388 (B1/A0/S0), 410 (B1/A0/S0), 432 (B1/A0/S0), 454 (B1/A0/S0), 476 (B1/A0/S0), 498 (B1/A0/S0), 520 (B1/A0/S0), 542 (B1/A0/S0), 564 (B1/A0/S0), 586 (B1/A0/S0), 618 (B1/A0/S0), 640 (B1/A0/S0)
- `Delete Test Opportunity` / `CSE Department` — 23 (B0/A0/S0), 38 (B0/A0/S0), 53 (B0/A0/S0), 68 (B0/A0/S0), 83 (B0/A0/S0), 98 (B0/A0/S0), 113 (B0/A0/S0), 133 (B0/A0/S0), 153 (B0/A0/S0), 183 (B0/A0/S0), 205 (B0/A0/S0), 230 (B0/A0/S0), 252 (B0/A0/S0), 277 (B0/A0/S0), 299 (B0/A0/S0), 323 (B0/A0/S0), 345 (B0/A0/S0), 367 (B0/A0/S0), 389 (B0/A0/S0), 411 (B0/A0/S0), 433 (B0/A0/S0), 455 (B0/A0/S0), 477 (B0/A0/S0), 499 (B0/A0/S0), 521 (B0/A0/S0), 543 (B0/A0/S0), 565 (B0/A0/S0), 587 (B0/A0/S0), 619 (B0/A0/S0), 641 (B0/A0/S0)
- `Never Bookmarked` / `CSE Department` — 24 (B0/A0/S0), 39 (B0/A0/S0), 54 (B0/A0/S0), 69 (B0/A0/S0), 84 (B0/A0/S0), 99 (B0/A0/S0), 114 (B0/A0/S0), 134 (B0/A0/S0), 154 (B0/A0/S0), 184 (B0/A0/S0), 206 (B0/A0/S0), 231 (B0/A0/S0), 253 (B0/A0/S0), 278 (B0/A0/S0), 300 (B0/A0/S0), 324 (B0/A0/S0), 346 (B0/A0/S0), 368 (B0/A0/S0), 390 (B0/A0/S0), 412 (B0/A0/S0), 434 (B0/A0/S0), 456 (B0/A0/S0), 478 (B0/A0/S0), 500 (B0/A0/S0), 522 (B0/A0/S0), 544 (B0/A0/S0), 566 (B0/A0/S0), 588 (B0/A0/S0), 620 (B0/A0/S0), 642 (B0/A0/S0)
- `Trackable Opportunity` / `CSE Department` — 125 (B0/A0/S0), 145 (B0/A0/S0), 175 (B0/A0/S0), 197 (B0/A0/S0), 222 (B0/A0/S0), 244 (B0/A0/S0), 268 (B0/A0/S0), 291 (B0/A0/S0), 315 (B0/A0/S0), 337 (B0/A0/S0), 359 (B0/A0/S0), 381 (B0/A0/S0), 403 (B0/A0/S0), 425 (B0/A0/S0), 447 (B0/A0/S0), 469 (B0/A0/S0), 491 (B0/A0/S0), 513 (B0/A0/S0), 535 (B0/A0/S0), 557 (B0/A0/S0), 579 (B0/A0/S0), 611 (B0/A0/S0), 633 (B0/A0/S0)
- `Default Status Test` / `CSE Department` — 126 (B0/A1/S0), 146 (B0/A1/S0), 176 (B0/A1/S0), 198 (B0/A1/S0), 223 (B0/A1/S0), 245 (B0/A1/S0), 269 (B0/A1/S0), 292 (B0/A1/S0), 316 (B0/A1/S0), 338 (B0/A1/S0), 360 (B0/A1/S0), 382 (B0/A1/S0), 404 (B0/A1/S0), 426 (B0/A1/S0), 448 (B0/A1/S0), 470 (B0/A1/S0), 492 (B0/A1/S0), 514 (B0/A1/S0), 536 (B0/A1/S0), 558 (B0/A1/S0), 580 (B0/A1/S0), 612 (B0/A1/S0), 634 (B0/A1/S0)
- `List Applications Test` / `CSE Department` — 127 (B0/A1/S0), 147 (B0/A1/S0), 177 (B0/A1/S0), 199 (B0/A1/S0), 224 (B0/A1/S0), 246 (B0/A1/S0), 270 (B0/A1/S0), 293 (B0/A1/S0), 317 (B0/A1/S0), 339 (B0/A1/S0), 361 (B0/A1/S0), 383 (B0/A1/S0), 405 (B0/A1/S0), 427 (B0/A1/S0), 449 (B0/A1/S0), 471 (B0/A1/S0), 493 (B0/A1/S0), 515 (B0/A1/S0), 537 (B0/A1/S0), 559 (B0/A1/S0), 581 (B0/A1/S0), 613 (B0/A1/S0), 635 (B0/A1/S0)
- `Update Status Test` / `CSE Department` — 128 (B0/A1/S0), 148 (B0/A1/S0), 178 (B0/A1/S0), 200 (B0/A1/S0), 225 (B0/A1/S0), 247 (B0/A1/S0), 271 (B0/A1/S0), 294 (B0/A1/S0), 318 (B0/A1/S0), 340 (B0/A1/S0), 362 (B0/A1/S0), 384 (B0/A1/S0), 406 (B0/A1/S0), 428 (B0/A1/S0), 450 (B0/A1/S0), 472 (B0/A1/S0), 494 (B0/A1/S0), 516 (B0/A1/S0), 538 (B0/A1/S0), 560 (B0/A1/S0), 582 (B0/A1/S0), 614 (B0/A1/S0), 636 (B0/A1/S0)
- `Ownership Test` / `CSE Department` — 129 (B0/A1/S0), 149 (B0/A1/S0), 179 (B0/A1/S0), 201 (B0/A1/S0), 226 (B0/A1/S0), 248 (B0/A1/S0), 272 (B0/A1/S0), 295 (B0/A1/S0), 319 (B0/A1/S0), 341 (B0/A1/S0), 363 (B0/A1/S0), 385 (B0/A1/S0), 407 (B0/A1/S0), 429 (B0/A1/S0), 451 (B0/A1/S0), 473 (B0/A1/S0), 495 (B0/A1/S0), 517 (B0/A1/S0), 539 (B0/A1/S0), 561 (B0/A1/S0), 583 (B0/A1/S0), 615 (B0/A1/S0), 637 (B0/A1/S0)
- `Campus Coding Contest` / `Coding Club` — 165 (B1/A0/S1), 166 (B1/A0/S1), 195 (B0/A0/S1), 196 (B0/A0/S1), 217 (B0/A0/S1), 218 (B0/A0/S1), 242 (B0/A0/S1), 243 (B0/A0/S1), 265 (B0/A0/S1), 266 (B0/A0/S1), 289 (B0/A0/S1), 290 (B0/A0/S1), 312 (B0/A0/S1), 313 (B0/A0/S1), 335 (B0/A0/S1), 336 (B0/A0/S1), 357 (B0/A0/S1), 358 (B0/A0/S1), 379 (B0/A0/S1), 380 (B0/A0/S1), 401 (B0/A0/S1), 402 (B0/A0/S1), 423 (B0/A0/S1), 424 (B0/A0/S1), 445 (B0/A0/S1), 446 (B0/A0/S1), 467 (B0/A0/S1), 468 (B0/A0/S1), 489 (B0/A0/S1), 490 (B0/A0/S1), 511 (B0/A0/S1), 512 (B0/A0/S1), 533 (B0/A0/S1), 534 (B0/A0/S1), 555 (B0/A0/S1), 556 (B0/A0/S1), 577 (B0/A0/S1), 578 (B0/A0/S1), 599 (B0/A0/S1), 600 (B0/A0/S1), 631 (B0/A0/S1), 632 (B0/A0/S1), 653 (B0/A0/S1), 654 (B0/A0/S1)
- `React and Python Internship 4` / `Phase 8 Org` — 219 (B0/A4/S0), 220 (B0/A0/S0), 221 (B0/A0/S0), 264 (B0/A0/S0), 267 (B0/A0/S0), 276 (B0/A0/S0), 306 (B0/A0/S0), 314 (B0/A0/S0)

## Repeated application URL groups (IDs)

- `https://example.com/register` (550 rows) — 1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 161, 162, 163, 164, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 191, 192, 193, 194, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 213, 214, 215, 216, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 238, 239, 240, 241, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 260, 261, 262, 263, 268, 269, 270, 271, 272, 273, 274, 275, 277, 278, 279, 280, 281, 282, 283, 285, 286, 287, 288, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 308, 309, 310, 311, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 331, 332, 333, 334, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 353, 354, 355, 356, 359, 360, 361, 362, 363, 364, 365, 366, 367, 368, 369, 370, 371, 372, 373, 375, 376, 377, 378, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 394, 395, 397, 398, 399, 400, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 416, 417, 419, 420, 421, 422, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 441, 442, 443, 444, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 463, 464, 465, 466, 469, 470, 471, 472, 473, 474, 475, 476, 477, 478, 479, 480, 481, 482, 483, 485, 486, 487, 488, 491, 492, 493, 494, 495, 496, 497, 498, 499, 500, 501, 502, 503, 504, 505, 507, 508, 509, 510, 513, 514, 515, 516, 517, 518, 519, 520, 521, 522, 523, 524, 525, 526, 527, 529, 530, 531, 532, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 551, 552, 553, 554, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 573, 574, 575, 576, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 595, 596, 597, 598, 611, 612, 613, 614, 615, 616, 617, 618, 619, 620, 621, 622, 623, 624, 625, 627, 628, 629, 630, 633, 634, 635, 636, 637, 638, 639, 640, 641, 642, 643, 644, 645, 646, 647, 649, 650, 651, 652
- `https://example.com/eval` (8 rows) — 167, 168, 169, 170, 171, 172, 173, 174
- `https://hack.com/` (8 rows) — 219, 220, 221, 264, 267, 276, 306, 314

## Placeholder-looking deadlines

- ID 219: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `admin`, created 2026-09-25T21:55:51.388304+00:00, B0/A4/S0
- ID 220: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `admin`, created 2026-09-25T21:56:51.219531+00:00, B0/A0/S0
- ID 221: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `admin`, created 2026-09-25T21:57:17.977251+00:00, B0/A0/S0
- ID 264: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `organizer`, created 2026-09-25T22:15:17.449134+00:00, B0/A0/S0
- ID 267: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `organizer`, created 2026-09-25T22:15:28.125387+00:00, B0/A0/S0
- ID 276: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `organizer`, created 2026-09-25T22:16:48.919343+00:00, B0/A0/S0
- ID 306: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `organizer`, created 2026-09-25T22:24:06.040882+00:00, B0/A0/S0
- ID 314: `React and Python Internship 4` / `Phase 8 Org`, 2027-12-31, `organizer`, created 2026-09-25T22:32:43.200863+00:00, B0/A0/S0

## Missing or invalid application URLs

- 44 rows, all `organizer_submission`: IDs 165, 166, 195, 196, 217, 218, 242, 243, 265, 266, 289, 290, 312, 313, 335, 336, 357, 358, 379, 380, 401, 402, 423, 424, 445, 446, 467, 468, 489, 490, 511, 512, 533, 534, 555, 556, 577, 578, 599, 600, 631, 632, 653, 654.
- Their linked submission count is 44; IDs 165 and 166 each also have one bookmark.

## Verified IDs 655–658

All four were left unchanged.

## Approved Phase 8 limited-cleanup review

The inspected database is the local `nexora_dev` database. Every foreign key referencing `opportunities` was enumerated: `applications.opportunity_id`, `bookmarks.opportunity_id`, `submissions.opportunity_id`, `opportunity_eligibility.opportunity_id`, and `opportunity_skills.opportunity_id`.

| ID | Source type | Applications | Bookmarks | Submissions | Eligibility rows | Skill links | Assessment |
|---:|---|---:|---:|---:|---:|---:|---|
| 219 | admin | 4 | 0 | 0 | 1 | 2 | Canonical; retain, including all four applications |
| 220 | admin | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 221 | admin | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 264 | organizer | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 267 | organizer | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 276 | organizer | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 306 | organizer | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |
| 314 | organizer | 0 | 0 | 0 | 1 | 2 | Likely test duplicate; matches hardcoded E2E fixture; retain because dependent rows exist |

The seven candidate duplicates have no user activity references, but each has eligibility and skill relationship rows. Under the approved rule that any dependent record blocks deletion, none qualifies. The source code match and creation timestamps indicate likely test/demo data, but the database has no provenance field that proves who created them. No opportunity was deleted, no backup was needed, and the development database received no writes during this review.

The 88 exact-match groups and 21 title/organization groups outside this Phase 8 review remain untouched and require separate review. IDs 655–658 remain unchanged; ID 658 still has its one bookmark.

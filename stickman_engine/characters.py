"""Hand-authored layered SVG character presets."""
from .drawing import path, circle, rect, line, group, STROKE

W, H = 420, 560
PAPER = "#f4f1e9"

def _face():
    return group(
        circle(210, 145, 63, "#f0c9a6") +
        path("M151 139 Q154 77 211 77 Q266 78 270 139 Q247 112 222 111 Q190 108 151 139", "#4a4039") +
        path("M177 151 q10 -8 19 0 M224 151 q10 -8 19 0", "none", "#342f2c", 4) +
        path("M205 157 q-7 14 4 15 M190 184 Q210 194 231 182", "none", "#9a6256", 3) +
        path("M151 132 Q145 158 158 179 M267 132 Q276 160 261 180", "none", "#d99f80", 2)
    )

def _boots_legs(pants="#4b5960"):
    return group(
        path("M181 321 Q177 365 174 407 L169 476 Q168 493 184 495 L201 492 Q209 486 204 471 L211 404 L222 331", pants) +
        path("M224 329 Q237 365 241 408 L245 474 Q246 491 262 494 L279 490 Q286 482 278 467 L270 400 L260 326", pants) +
        path("M169 477 Q183 468 204 478 L208 510 Q202 520 161 518 Q149 514 158 501 Z", "#343638") +
        path("M244 478 Q260 469 279 478 L292 505 Q296 516 283 519 L245 516 Q234 512 238 500 Z", "#343638") +
        path("M163 501 Q182 496 204 504 M244 502 Q265 495 288 505", "none", "#77736a", 2)
    )

def _arms(sleeve="#586c76", glove="#d7b99d"):
    return group(
        path("M165 215 Q144 222 132 250 L105 301 Q96 319 111 329 Q124 336 135 318 L169 271 L190 245", sleeve) +
        path("M255 215 Q278 220 288 246 L310 289 Q319 306 305 319 Q292 329 280 309 L254 274 L235 245", sleeve) +
        path("M105 301 Q94 317 108 330 Q120 339 135 319 L143 306 Q126 311 119 295 Z", glove) +
        path("M306 291 Q324 306 310 322 Q296 336 281 313 L274 298 Q291 305 298 286 Z", glove) +
        path("M143 253 l18 12 M274 251 l-17 13", "none", "#34434a", 2.5)
    )

def _torso(base="#657b83", shadow="#485b63"):
    return group(
        path("M174 197 Q188 188 210 190 Q236 188 248 198 L270 225 L259 326 Q210 345 161 326 L150 226 Z", base) +
        path("M174 197 L210 222 L248 197 L238 237 L210 250 L182 237 Z", shadow) +
        path("M210 222 L210 329 M178 252 L193 259 M242 252 L227 259", "none", "#d0d0c6", 2.4) +
        path("M163 283 Q210 295 258 283", "none", shadow, 2.5) +
        rect(188, 267, 44, 35, 4, "#53646a", width=2) +
        path("M197 276 h26 M197 285 h18", "none", "#c0c4bc", 2)
    )

def soldier():
    s = _boots_legs("#53636a") + _arms("#667b83", "#d8b99d")
    s += _torso("#71858b", "#53666d")
    # backpack, straps and ammunition pouches
    s += group(
        path("M157 213 Q130 205 127 232 L130 285 Q134 300 158 292 L169 237 Z", "#8a8875") +
        path("M137 231 Q147 221 158 231 M136 268 Q148 260 160 269", "none", "#4c514c", 3) +
        path("M181 203 L194 278 M239 203 L226 278", "none", "#c0a66e", 7) +
        rect(163, 306, 30, 33, 4, "#8a8066", width=2) +
        rect(227, 306, 30, 33, 4, "#8a8066", width=2) +
        rect(199, 300, 22, 22, 3, "#c5a65f", width=2)
    )
    # rifle held diagonally in front, stylized and safely non-functional
    s += group(
        path("M267 301 L116 369 L105 356 L257 286 Z", "#454b4d", width=3) +
        path("M110 357 L92 362 L84 349 L102 340 Z", "#8c735b", width=3) +
        path("M180 337 L191 361 L178 367 L166 344 Z", "#6b6257", width=2.5) +
        path("M248 291 L279 278 L286 287 L257 304 Z", "#b1aaa0", width=2.5) +
        line(120, 360, 257, 299, "#b9b8ae", 1.8)
    )
    s += _face()
    s += group(
        path("M145 119 Q146 66 210 62 Q273 65 276 119 L266 137 Q211 116 154 138 Z", "#596a70") +
        path("M143 121 Q210 101 278 121 L274 135 Q210 119 147 139 Z", "#3f4b50") +
        path("M190 77 Q210 68 231 78 L229 91 Q210 85 191 91 Z", "#c2a45f", width=2) +
        path("M207 80 l5 11", "none", "#e2d3a3", 2)
    )
    return s

def knight():
    s = _boots_legs("#555d62") + _arms("#879096", "#aeb4b5")
    s += _torso("#9ba4a5", "#68757a")
    # plate armor overlays
    s += group(
        path("M174 198 L210 219 L246 198 L260 229 L247 275 L210 290 L173 275 L160 229 Z", "#aeb7b7") +
        path("M210 220 L210 287 M175 231 L193 246 L181 266 M245 231 L227 246 L239 266", "none", "#626e72", 3) +
        path("M178 202 L193 215 L183 230 L165 224 Z M242 202 L227 215 L237 230 L255 224 Z", "#d2d5d0", width=2.5) +
        path("M186 292 Q210 304 234 292 L239 322 Q210 335 181 322 Z", "#727d80") +
        rect(198, 296, 24, 25, 3, "#c4a45d", width=2) +
        path("M210 299 l7 8 -7 8 -7 -8 Z", "#e4d39c", width=1.5)
    )
    s += group(
        path("M149 213 Q129 210 124 236 L132 267 Q147 276 166 255 L174 226 Z", "#aab3b4") +
        path("M250 213 Q273 210 281 237 L270 267 Q255 276 238 255 L246 226 Z", "#aab3b4") +
        path("M130 239 L158 252 M273 239 L245 252", "none", "#687478", 2.5) +
        path("M179 326 L171 379 L191 383 L207 336 M241 326 L249 379 L229 383 L213 336", "none", "#d3d6d1", 3)
    )
    # shield and sword silhouettes
    s += group(
        path("M91 260 Q119 250 143 265 L139 334 Q119 360 98 335 Z", "#7d8790") +
        path("M99 270 L135 270 L132 329 Q117 345 104 329 Z", "#9ea8a9", width=2) +
        path("M117 274 L124 297 L117 319 L110 297 Z", "#c5a45e", width=2) +
        path("M305 210 L316 211 L309 333 L298 333 Z", "#c6c9c4", width=2.5) +
        path("M291 218 L326 220 L325 231 L290 229 Z", "#8d7049", width=2.5) +
        path("M303 330 L316 330 L309 353 Z", "#b9bdb8", width=2)
    )
    s += _face()
    s += group(
        path("M150 137 Q143 104 161 83 L188 68 L235 68 L261 91 L270 136 L249 143 L244 111 L210 101 L176 112 L169 143 Z", "#858f91") +
        path("M160 91 L210 55 L260 91 L250 105 L210 82 L171 107 Z", "#aeb7b6") +
        path("M174 119 Q210 105 246 119 L242 137 Q210 126 178 139 Z", "#555f64") +
        path("M191 91 L210 79 L229 91", "none", "#d8d9d2", 3) +
        path("M202 61 L210 40 L218 61", "#9a714b", width=2)
    )
    return s

def police():
    s = _boots_legs("#343f4a") + _arms("#344c61", "#d8b99d")
    s += _torso("#3c5870", "#263d52")
    s += group(
        path("M182 197 L210 220 L238 197 L231 237 L210 250 L189 237 Z", "#e2e2d8") +
        path("M202 221 L210 230 L218 221", "none", "#3d5264", 2.5) +
        path("M210 230 L210 266", "none", "#d9d9cf", 2) +
        path("M178 252 L193 258 L190 274 L175 270 Z", "#b6a15d", width=2) +
        path("M241 252 L227 258 L230 274 L245 270 Z", "#b6a15d", width=2) +
        rect(194, 260, 32, 38, 4, "#30495d", width=2) +
        path("M200 270 h20 M200 280 h20", "none", "#9eabb0", 2)
    )
    s += group(
        path("M182 300 L238 300 L241 319 Q210 329 179 319 Z", "#202a32") +
        rect(199, 300, 22, 21, 3, "#c1a45d", width=2) +
        path("M210 303 l6 7 -6 7 -6 -7 Z", "#eee0a6", width=1.5) +
        rect(159, 306, 29, 31, 4, "#273b4d", width=2) +
        rect(232, 306, 29, 31, 4, "#273b4d", width=2) +
        rect(266, 251, 20, 35, 4, "#202a32", width=2) +
        path("M270 258 h12 M270 265 h12", "none", "#9ba7a9", 2) +
        path("M129 272 L116 289 L126 301 L141 280 Z", "#303b43", width=2)
    )
    s += _face()
    s += group(
        path("M151 126 Q152 79 210 77 Q267 79 269 126 L254 135 Q210 117 166 135 Z", "#293b4d") +
        path("M142 124 Q210 111 278 124 L273 137 Q210 125 147 138 Z", "#1f2d3b") +
        path("M192 89 Q210 80 228 89 L225 104 Q210 98 195 104 Z", "#c0a35c", width=2) +
        path("M207 89 l3 9", "none", "#f0df9d", 2)
    )
    return s

PRESETS = {"soldier": soldier, "knight": knight, "police": police}

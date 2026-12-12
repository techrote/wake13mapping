# Salt Bell · independently gated rest composite

Exact native 1672×941 original blob `196da808e53460a2497da44b55355b27c0b9c3c0` ([arrival](https://github.com/techrote/wake13mapping/commit/ddd6cb9a7b80fd56c16308261ec34388cb67ca69)); fork matte at (858,586), 772×282, blob `02d8773f706f657cd99973c39ec69629b78fb2b6` ([fork](https://github.com/techrote/wake13mapping/commit/f69244df5a6c7300624ea5de0df264b3b8177fe2)); [rest and contact shadow](https://github.com/techrote/wake13mapping/commit/a2e33f6b681120072b26fc5a07906451ea57358e) blobs `c3b0d976c31c0e71290752e30e73147270f6ce37` and `c8d3b99d6fd6eed7a6967069061d022490e42e5f`. Same camera, no geometric transform and no new art.

**Solid object exact: PASS.** All 58,234 A255 source-object pixels match RGB exactly; grip (940,802) A255, open-prong centre (1250,712) A0. No support intersection between shadow and the fork. **Whole rest fit: HOLD.** The 2,233 fractional edge pixels include 1,693 differing by more than eight sRGB code values (worst 138); shadow-only support contains 14,119 such pixels (worst 65). In the 7×7 open-prong crop centred at the witness, 40/49 differ by more than eight (worst 51). Correct transparency alone is not a seam pass. [Difference crop](difference.png), 5× max-channel absolute error with black exact. [Numbers](gate.json) · [reproduce](gate.py). Next: rework source-colour decontamination and lift transition only around the fringes/tines; use original for idle rather than relabelling the rendered rest as exact. No kinematics or runtime qualification.

- `difference.png` · `6a28f5bd5e31a6ad106b5b181c0c6fb5fd2ddb5c`
- `gate.py` · `d5beb1fdd649a821934f3e5750edbe941c44f774`
- `gate.json` · `fb18c0d3e453bdd4b7f5eb574f3e1f28605b4ced`

// Correr na raiz do repositório:
//   node --test supabase/functions/_shared/pricing.test.ts
import { test } from "node:test";
import assert from "node:assert/strict";
import { getTourDurationHours, TOUR_PRICING } from "./pricing.ts";

const OPTIONS = TOUR_PRICING["a-la-carte"].durationOptions!;

function eachOption(check: (hours: number, cents: number, tuks: number) => void) {
  for (const [h, euros] of Object.entries(OPTIONS)) {
    for (const tuks of [1, 2, 3]) check(Number(h), euros * 100 * tuks, tuks);
  }
}

test("à la carte: preço de tabela dá a duração escolhida", () => {
  eachOption((h, cents, tuks) =>
    assert.equal(getTourDurationHours("a-la-carte", cents, tuks), h)
  );
});

test("à la carte: com 15% de desconto a duração não muda", () => {
  eachOption((h, cents, tuks) =>
    assert.equal(getTourDurationHours("a-la-carte", Math.round(cents * 0.85), tuks), h)
  );
});

test("à la carte: reserva paga antes de um aumento mantém a duração", () => {
  const original = { ...OPTIONS };
  const antigos = { 1: 120, 2: 180, 3: 240, 4: 300, 5: 360 };
  // Proposta para 2027, só para o teste.
  Object.assign(OPTIONS, { 1: 130, 2: 200, 3: 265, 4: 330, 5: 395 });
  try {
    for (const [h, euros] of Object.entries(antigos)) {
      assert.equal(getTourDurationHours("a-la-carte", euros * 100, 1), Number(h));
    }
    eachOption((h, cents, tuks) =>
      assert.equal(getTourDurationHours("a-la-carte", Math.round(cents * 0.85), tuks), h)
    );
  } finally {
    Object.assign(OPTIONS, original);
  }
});

test("à la carte: valor em falta ou acima da tabela assume 5 h", () => {
  assert.equal(getTourDurationHours("a-la-carte", 0, 1), 5);
  assert.equal(getTourDurationHours("a-la-carte", 99900, 1), 5);
});

test("tours fixos: a duração não depende do valor pago", () => {
  assert.equal(getTourDurationHours("belem", 15300, 1), 2);
  assert.equal(getTourDurationHours("lisboa-autentica", 1, 1), 1.5);
});

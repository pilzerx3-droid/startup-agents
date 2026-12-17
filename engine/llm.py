"""Claude-Aufrufe mit Kostenerfassung und Budgetbremse."""
import threading

import anthropic

from . import config


class BudgetExceeded(Exception):
    pass


class LLM:
    def __init__(self, state):
        self.client = anthropic.Anthropic()
        self.state = state  # verwaltet budget["spent_usd"]
        self.lock = threading.Lock()

    def _check_budget(self, model):
        with self.lock:
            budget = self.state.budget
            spent = budget["spent_usd"]
        needed = config.MAX_COST_PER_CALL_USD.get(model, 0.5)
        if spent + needed > config.MONTHLY_BUDGET_USD:
            raise BudgetExceeded(
                f"Monatsbudget erreicht: {spent:.2f} von {config.MONTHLY_BUDGET_USD:.2f} USD"
            )

    def _book(self, model, usage):
        price_in, price_out = config.PRICES.get(model, (4.0, 20.0))
        input_tokens = (
            usage.input_tokens
            + (usage.cache_creation_input_tokens or 0)
            + (usage.cache_read_input_tokens or 0)
        )
        cost = (input_tokens * price_in + usage.output_tokens * price_out) / 1_000_000
        with self.lock:
            self.state.budget["spent_usd"] = round(self.state.budget["spent_usd"] + cost, 6)
            self.state.budget["calls"] += 1
        return cost

    def parse(self, model, system, prompt, schema, max_tokens=16000, effort="medium"):
        """Ruft Claude auf und gibt eine validierte Pydantic-Instanz zurück (oder None)."""
        self._check_budget(model)
        try:
            response = self.client.messages.parse(
                model=model,
                max_tokens=max_tokens,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                output_config={"effort": effort},
                output_format=schema,
            )
        except anthropic.RateLimitError as e:
            print(f"  Rate-Limit: {e}")
            return None
        except anthropic.APIStatusError as e:
            print(f"  API-Fehler {e.status_code}: {e.message}")
            return None
        except anthropic.APIConnectionError as e:
            print(f"  Verbindungsfehler: {e}")
            return None

        cost = self._book(model, response.usage)
        print(f"  {model}: {cost:.4f} USD (Monat: {self.state.budget['spent_usd']:.2f} USD)")
        if response.stop_reason in ("refusal", "max_tokens"):
            print(f"  Abbruch: {response.stop_reason}")
            return None
        return response.parsed_output

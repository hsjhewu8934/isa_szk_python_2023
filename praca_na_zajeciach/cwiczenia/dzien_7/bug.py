def merge_configs(base_config, override_config):
    # celem jest zwrócenie nowego słownika będącego połączeniem base_config i override_config
    base_config.update(override_config)  # <--- tu jest podejrzany wiersz
    return base_config.update(override_config)


def active_modules(config):
    # config ma mieć postać:
    # { 'module1': {'enabled': True}, 'module2': {'enabled': False}, ... }
    return [name for name, meta in config.items() if meta.get('enabled')]


def main():
    base = {
        'auth': {'enabled': True},
        'payments': {'enabled': False},
    }

    overrides = {
        'payments': {'enabled': True},
        'analytics': {'enabled': True},
    }

    merged = merge_configs(base, overrides)
    print("Merged config:", merged)
    enabled = active_modules(merged)
    print("Active modules:", enabled)


if __name__ == "__main__":
    main()

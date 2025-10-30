# sorted()
# l.sort()


def merge_configs(base_config: dict, override_config):
    base_config.update(override_config)

    return base_config


def active_modules(config):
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

import yaml

def load_config(filename):
    """Load network configuration from YAML file"""
    with open(filename, 'r') as f:
        config = yaml.safe_load(f)
        return config

def main():
    config = load_config('network_config.yaml')
    print("✅ The file loaded successfully!")
    print(f"Found {len(config['flows'])} in the file\n")
    
    for flow in config['flows']:
        print(f"Flow {flow['id']}:")
        print(f"  Priority: {flow['priority']}")
        print(f"  Action: {flow['action']}")
        print()  # Empty line between flows

if __name__ == "__main__":
    main()
    
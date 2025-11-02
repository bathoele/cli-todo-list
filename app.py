import click

@click.command()
@click.option('--name', prompt='Your name', help='The name of the user.')

def greet(name):
    """Simple program that greets user."""
    click.echo(f"Hello, {name}! Welcome to CLI tools.")

if __name__ == '__main__':
    greet()

# testing
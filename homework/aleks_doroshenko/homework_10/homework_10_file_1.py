def finish_me(func):
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)
        print('finished')
    return wrapper


@finish_me
def print_text(text: str) -> None:
    print(text)


print_text('hello')

listanum = []
mai = men = 0
for c in range(0, 5):
    listanum.append(int(input(f'digite um valor para a posição {c} : ')))
    if c == 0:
        mai = men = listanum[c]
    else:
        if listanum[c] > mai:
            mai = listanum[c]
        if listanum[c] < men:
            men = listanum[c]
print('=-' * 19)
print(f'você digitou os valores {listanum}')
print(f'O maior valor digitado foi {mai} nas posiçoes ', end='')
for i, v in enumerate(listanum):
    if listanum[i] == mai:
        print(f'{i}... ', end='')
print()
print(f'O menor valor digitado foi {men} nas posiçoes ', end='')
for i, v in enumerate(listanum):
    if listanum[i] == men:
        print(f'{i}... ', end='')
print()

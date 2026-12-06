class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank = set(bank)
        q = deque([(startGene, 0)])
        visited = {startGene}

        while q:
            gene, steps = q.popleft()

            if gene == endGene:
                return steps

            for i in range(len(gene)):
                for c in "ACGT":
                    mutation = gene[:i] + c + gene[i+1:]

                    if mutation in bank and mutation not in visited:
                        q.append((mutation, steps + 1))
                        visited.add(mutation)

        return -1
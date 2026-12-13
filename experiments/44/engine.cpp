#include <bits/stdc++.h>
using namespace std;
// Map ordered pair to the first bifolio where seen, or -1 for multiple.
struct Entry {
  uint32_t key;
  int version, sheet;
};
constexpr int N = 1 << 19;
Entry tbl[N];
int version = 0;
inline Entry &lookup(uint32_t key) {
  uint32_t i = (key * 2654435769u) >> (32 - 19);
  while (tbl[i].version == version && tbl[i].key != key)
    i = (i + 1) & (N - 1);
  return tbl[i];
}
struct Pair {
  int i, j, b;
};
vector<Pair> edges[2];
vector<int> words, original;
vector<vector<int>> groups;
int main(int argc, char **argv) {
  mt19937 gen(440887);
  int w, b, line, g, last = -1, first = 0;
  while (cin >> w >> b >> line >> g) {
    int i = words.size();
    if (line != last)
      first = i;
    for (int j = max(i - 4, first); j < i; j++)
      edges[i - j > 1].push_back({j, i, b});
    if (g >= int(groups.size()))
      groups.resize(g + 1);
    groups[g].push_back(i);
    words.push_back(w);
    last = line;
  }
  original = words;
  cout << "trial\tlag\tmoved\tn\tforward\treverse\trepeat\n";
  for (int r = 0; r <= atoi(argv[1]); r++) {
    int moved = 0;
    if (r) {
      if (argc > 2)
        words = original;
      double rate = argc > 2 ? atof(argv[2]) : 1;
      for (auto &u : groups) {
        if (argc > 2 && !bernoulli_distribution(rate)(gen))
          continue;
        for (int j = u.size() - 1; j > 0; --j)
          swap(words[u[j]], words[u[uniform_int_distribution<int>(0, j)(gen)]]);
      }
    }
    for (int i = 0; i < int(words.size()); i++)
      moved += words[i] != original[i];
    for (int k = 0; k < 2; k++) {
      version++;
      int f = 0, h = 0, eq = 0;
      for (auto [i, j, s] : edges[k]) {
        if (words[i] == words[j]) {
          eq++;
          continue;
        }
        uint32_t key = (words[i] << 16) | words[j];
        auto &a = lookup(key);
        if (a.version != version)
          a = {key, version, s};
        else if (s != a.sheet)
          a.sheet = -1;
      }
      for (auto [i, j, s] : edges[k]) {
        if (words[i] == words[j])
          continue;
        auto &a = lookup((words[i] << 16) | words[j]);
        f += a.sheet != s;
        auto &b = lookup((words[j] << 16) | words[i]);
        h += b.version == version && b.sheet != s;
      }
      cout << r << '\t' << k << '\t' << moved << '\t' << edges[k].size() << '\t'
           << f << '\t' << h << '\t' << eq << '\n';
    }
  }
}

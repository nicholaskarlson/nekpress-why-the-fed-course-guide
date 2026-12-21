-- Turn ::: further ::: blocks into a LaTeX box (PDF); HTML keeps the div and
-- its class, which css/guide.css styles.
function Div(el)
  if el.classes:includes("further") and FORMAT:match("latex") then
    local blocks = { pandoc.RawBlock("latex", "\\begin{nekfurther}") }
    for _, b in ipairs(el.content) do table.insert(blocks, b) end
    table.insert(blocks, pandoc.RawBlock("latex", "\\end{nekfurther}"))
    return blocks
  end
end

-- Drop-in G8f: keep short tables whole. Before a table of 20 rows or fewer,
-- ask LaTeX for enough room on the page; if there is not, the table starts
-- on the next page instead of leaving its last rows (or its header) alone.
-- The request goes before the heading and the sentence that introduce the
-- table, if any, so that they move with it and no heading is left at the
-- foot of a page. Works with the table structure of pandoc 2.10 and later,
-- and the older one.
local function table_rows(el)
  local n = 0
  if el.bodies then
    for _, b in ipairs(el.bodies) do
      n = n + #b.body
    end
    if el.head and el.head.rows then
      n = n + #el.head.rows
    end
  elseif el.rows then
    n = #el.rows + 1
  end
  return n
end

local function ends_with_colon(el)
  if el.t ~= "Para" and el.t ~= "Plain" then
    return false
  end
  local last = el.content[#el.content]
  return last ~= nil and last.t == "Str" and last.text:sub(-1) == ":"
end

local function keep_tables(blocks)
  local out = {}
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    if b.t == "Div" then
      b.content = keep_tables(b.content)
    end
    table.insert(out, b)
    i = i + 1
  end
  -- Second pass: insert the requests, walking back over an introducing
  -- sentence and a heading.
  local result = {}
  for _, b in ipairs(out) do
    if b.t == "Table" then
      local n = table_rows(b)
      if n > 0 and n <= 20 then
        local lines = math.floor(n * 1.6) + 4
        local back = 0
        local j = #result
        if j >= 1 and ends_with_colon(result[j]) then
          back = back + 1
          lines = lines + 3
          j = j - 1
        end
        local heads = 0
        while j >= 1 and result[j].t == "Header" and heads < 3 do
          back = back + 1
          lines = lines + 3
          heads = heads + 1
          j = j - 1
        end
        local raw = pandoc.RawBlock("latex", "\\needspace{" .. lines .. "\\baselineskip}")
        table.insert(result, #result - back + 1, raw)
      end
    end
    table.insert(result, b)
  end
  return result
end

function Pandoc(doc)
  if FORMAT:match("latex") then
    doc.blocks = keep_tables(doc.blocks)
  end
  return doc
end
